#!/usr/bin/env python3
"""Validate the OpenClaw VPS setup over SSH.

This script checks the core OpenClaw runtime, workspace files, and Tavily setup.
It exits with code 0 when all required checks pass, otherwise 1.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from dataclasses import dataclass
from typing import List, Optional


DEFAULT_HOST = "root@145.79.8.22"
DEFAULT_WORKSPACE = "/root/.openclaw/workspace"
DEFAULT_CONFIG = "/root/.openclaw/openclaw.json"
DEFAULT_ENV = "/root/.openclaw/.env"
DEFAULT_GATEWAY_SERVICE = "openclaw-gateway.service"
DEFAULT_GATEWAY_PORT = 18789
DEFAULT_OLLAMA_SERVICE = "ollama"
DEFAULT_OLLAMA_PORT = 11434
REQUIRED_WORKSPACE_FILES = [
    "AGENTS.default.md",
    "AGENTS.md",
    "BOOT.md",
    "BOOTSTRAP.md",
    "HEARTBEAT.md",
    "IDENTITY.md",
    "SOUL.md",
    "TOOLS.md",
    "USER.md",
    "MEMORY.md",
]


@dataclass
class CheckResult:
    name: str
    ok: bool
    detail: str
    required: bool = True


class SshRunner:
    def __init__(self, host: str, connect_timeout: int = 10) -> None:
        self.host = host
        self.connect_timeout = connect_timeout

    def run(self, remote_command: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                "ssh",
                "-o",
                "BatchMode=yes",
                "-o",
                f"ConnectTimeout={self.connect_timeout}",
                self.host,
                remote_command,
            ],
            capture_output=True,
            text=True,
        )

    def capture(self, remote_command: str) -> str:
        result = self.run(remote_command)
        if result.returncode != 0:
            stderr = result.stderr.strip() or result.stdout.strip() or "remote command failed"
            raise RuntimeError(stderr)
        return result.stdout.strip()


class Validator:
    def __init__(self, host: str, workspace: str, config_path: str) -> None:
        self.host = host
        self.workspace = workspace
        self.config_path = config_path
        self.ssh = SshRunner(host)
        self._config_cache: Optional[dict] = None

    def get_config(self) -> dict:
        if self._config_cache is None:
            raw = self.ssh.capture(f"cat {self.config_path}")
            self._config_cache = json.loads(raw)
        return self._config_cache

    def check_ssh(self) -> CheckResult:
        result = self.ssh.run("echo ok")
        if result.returncode == 0 and result.stdout.strip() == "ok":
            return CheckResult("SSH connectivity", True, f"connected to {self.host}")
        detail = result.stderr.strip() or result.stdout.strip() or "unable to connect"
        return CheckResult("SSH connectivity", False, detail)

    def check_openclaw_version(self) -> CheckResult:
        try:
            version = self.ssh.capture("openclaw --version")
            return CheckResult("OpenClaw CLI", True, version)
        except RuntimeError as exc:
            return CheckResult("OpenClaw CLI", False, str(exc))

    def check_service(self, service_name: str, label: str) -> CheckResult:
        result = self.ssh.run(f"systemctl is-active {service_name}")
        state = result.stdout.strip() or result.stderr.strip() or "unknown"
        return CheckResult(label, state == "active", state)

    def check_port(self, port: int, label: str) -> CheckResult:
        result = self.ssh.run(f"ss -tln | grep -q ':{port} '")
        detail = f"port {port} listening" if result.returncode == 0 else f"port {port} not listening"
        return CheckResult(label, result.returncode == 0, detail)

    def check_gateway_config_exists(self) -> CheckResult:
        result = self.ssh.run(f"test -f {self.config_path}")
        return CheckResult(
            "Gateway config file",
            result.returncode == 0,
            self.config_path if result.returncode == 0 else f"missing {self.config_path}",
        )

    def check_workspace_path(self) -> CheckResult:
        try:
            config = self.get_config()
        except Exception as exc:  # noqa: BLE001
            return CheckResult("Workspace path", False, f"config parse failed: {exc}")
        actual = config.get("agents", {}).get("defaults", {}).get("workspace")
        ok = actual == self.workspace
        detail = f"configured={actual}, expected={self.workspace}"
        return CheckResult("Workspace path", ok, detail)

    def check_workspace_files(self) -> CheckResult:
        missing: List[str] = []
        for filename in REQUIRED_WORKSPACE_FILES:
            result = self.ssh.run(f"test -f {self.workspace}/{filename}")
            if result.returncode != 0:
                missing.append(filename)
        if missing:
            return CheckResult("Workspace files", False, f"missing: {', '.join(missing)}")
        return CheckResult("Workspace files", True, f"{len(REQUIRED_WORKSPACE_FILES)} required files present")

    def check_tavily_env(self) -> CheckResult:
        result = self.ssh.run(f"grep -q '^TAVILY_API_KEY=' {DEFAULT_ENV}")
        detail = f"TAVILY_API_KEY present in {DEFAULT_ENV}" if result.returncode == 0 else f"TAVILY_API_KEY missing in {DEFAULT_ENV}"
        return CheckResult("Tavily API key", result.returncode == 0, detail)

    def check_tavily_plugin_loaded(self) -> CheckResult:
        result = self.ssh.run("openclaw plugins list 2>&1")
        output = (result.stdout or "") + (result.stderr or "")
        ok = "openclaw-tavily" in output and "loaded" in output.lower()
        detail = "openclaw-tavily loaded" if ok else "openclaw-tavily not loaded"
        return CheckResult("Tavily plugin", ok, detail)

    def check_tavily_tools_note(self) -> CheckResult:
        result = self.ssh.run(
            f"grep -q 'tavily_search' {self.workspace}/TOOLS.md && grep -q 'web_search' {self.workspace}/TOOLS.md"
        )
        detail = "TOOLS.md contains Tavily notes" if result.returncode == 0 else "TOOLS.md missing Tavily tool notes"
        return CheckResult("TOOLS.md Tavily notes", result.returncode == 0, detail, required=False)

    def check_ollama_model(self) -> CheckResult:
        result = self.ssh.run("ollama list | grep -q 'orca-mini'")
        detail = "orca-mini available" if result.returncode == 0 else "orca-mini not found"
        return CheckResult("Ollama model", result.returncode == 0, detail)

    def run_all(self, include_ollama: bool) -> List[CheckResult]:
        checks = [
            self.check_ssh(),
            self.check_openclaw_version(),
            self.check_gateway_config_exists(),
            self.check_service(DEFAULT_GATEWAY_SERVICE, "Gateway service"),
            self.check_port(DEFAULT_GATEWAY_PORT, "Gateway port"),
            self.check_workspace_path(),
            self.check_workspace_files(),
            self.check_tavily_env(),
            self.check_tavily_plugin_loaded(),
            self.check_tavily_tools_note(),
        ]
        if include_ollama:
            checks.extend(
                [
                    self.check_service(DEFAULT_OLLAMA_SERVICE, "Ollama service"),
                    self.check_port(DEFAULT_OLLAMA_PORT, "Ollama port"),
                    self.check_ollama_model(),
                ]
            )
        return checks


def print_summary(results: List[CheckResult]) -> int:
    required_failures = [result for result in results if result.required and not result.ok]
    optional_failures = [result for result in results if not result.required and not result.ok]

    print("=" * 60)
    print("OpenClaw VPS Setup Checkout")
    print("=" * 60)
    for result in results:
        status = "PASS" if result.ok else ("WARN" if not result.required else "FAIL")
        print(f"[{status}] {result.name}: {result.detail}")

    print("-" * 60)
    print(f"Required failures: {len(required_failures)}")
    print(f"Optional warnings: {len(optional_failures)}")

    if required_failures:
        print("Result: FAILED")
        return 1

    print("Result: OK")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate OpenClaw VPS setup over SSH.")
    parser.add_argument("--host", default=DEFAULT_HOST, help=f"SSH target (default: {DEFAULT_HOST})")
    parser.add_argument(
        "--workspace",
        default=DEFAULT_WORKSPACE,
        help=f"OpenClaw workspace path (default: {DEFAULT_WORKSPACE})",
    )
    parser.add_argument(
        "--config",
        default=DEFAULT_CONFIG,
        help=f"Gateway config path (default: {DEFAULT_CONFIG})",
    )
    parser.add_argument(
        "--skip-ollama",
        action="store_true",
        help="Skip Ollama service/model checks.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    validator = Validator(args.host, args.workspace, args.config)
    results = validator.run_all(include_ollama=not args.skip_ollama)
    return print_summary(results)


if __name__ == "__main__":
    sys.exit(main())
