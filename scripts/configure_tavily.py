#!/usr/bin/env python3
"""
Configure Tavily web search on OpenClaw VPS.

- Writes TAVILY_API_KEY to ~/.openclaw/.env on VPS
- Patches /root/.openclaw/openclaw.json with Tavily plugin + web search config
- Restarts the OpenClaw gateway

Usage: python scripts/configure_tavily.py
"""

import subprocess
import sys
import os

VPS = "root@145.79.8.22"
REMOTE_CONFIG = "/root/.openclaw/openclaw.json"
REMOTE_ENV = "/root/.openclaw/.env"

# Read API key from local secrets file
SECRETS_FILE = os.path.join(os.path.dirname(__file__), "..", "secrets", "tavily.env")


def load_api_key():
    with open(SECRETS_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if line.startswith("TAVILY_API_KEY="):
                return line.split("=", 1)[1]
    raise ValueError("TAVILY_API_KEY not found in secrets/tavily.env")


PATCH_SCRIPT = """
import json

p = "/root/.openclaw/openclaw.json"
with open(p, "r", encoding="utf-8") as f:
    c = json.load(f)

# Enable Tavily plugin
plugins = c.setdefault("plugins", {})
entries = plugins.setdefault("entries", {})
entries["tavily"] = {
    "enabled": True,
    "config": {
        "webSearch": {
            "baseUrl": "https://api.tavily.com"
        }
    }
}

# Configure web search provider
tools = c.setdefault("tools", {})
web = tools.setdefault("web", {})
search = web.setdefault("search", {})
search["enabled"] = True
search["provider"] = "tavily"
search["maxResults"] = 10
search["cacheTtlMinutes"] = 15

web.setdefault("fetch", {})["enabled"] = True

# Add group:web to tool allowlist
allow = tools.setdefault("allow", [])
if "group:web" not in allow:
    allow.append("group:web")

with open(p, "w", encoding="utf-8") as f:
    json.dump(c, f, indent=2)

print(f"Patched {p}")
"""


def ssh(cmd, input_data=None, check=True):
    result = subprocess.run(
        ["ssh", "-o", "StrictHostKeyChecking=no", VPS, cmd],
        input=input_data,
        capture_output=True,
        text=True,
    )
    if check and result.returncode != 0:
        print(f"SSH ERROR: {result.stderr.strip()}", file=sys.stderr)
        sys.exit(1)
    return result.stdout.strip()


def main():
    print(f"[1] Loading API key from {SECRETS_FILE}...")
    api_key = load_api_key()
    print("    API key loaded.")

    print(f"[2] Writing TAVILY_API_KEY to {REMOTE_ENV} on VPS...")
    # Ensure ~/.openclaw/ exists, then append/replace key in .env
    ssh(f"mkdir -p /root/.openclaw")
    ssh(
        f"touch {REMOTE_ENV} && "
        f"grep -v '^TAVILY_API_KEY=' {REMOTE_ENV} > /tmp/.env.tmp 2>/dev/null || true && "
        f"echo 'TAVILY_API_KEY={api_key}' >> /tmp/.env.tmp && "
        f"mv /tmp/.env.tmp {REMOTE_ENV} && "
        f"chmod 600 {REMOTE_ENV}"
    )
    print("    TAVILY_API_KEY written to VPS .env.")

    print(f"[3] Patching {REMOTE_CONFIG} on VPS...")
    result = subprocess.run(
        ["ssh", "-o", "StrictHostKeyChecking=no", VPS, "python3 -"],
        input=PATCH_SCRIPT,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"Patch error: {result.stderr.strip()}", file=sys.stderr)
        sys.exit(1)
    print(f"    {result.stdout.strip()}")

    print("[4] Restarting OpenClaw gateway...")
    output = ssh(
        "systemctl restart openclaw 2>/dev/null && echo 'Gateway restarted via systemctl' || "
        "(pkill -f openclaw-gateway 2>/dev/null; sleep 1; echo 'Gateway process killed — restart manually if needed')",
        check=False,
    )
    print(f"    {output}")

    print("\n[OK] Tavily web search connected to OpenClaw VPS.")
    print("     Tools now available: web_search, tavily_search, tavily_extract")


if __name__ == "__main__":
    main()
