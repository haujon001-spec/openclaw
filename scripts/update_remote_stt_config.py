#!/usr/bin/env python3
import json

p = "/root/.openclaw/openclaw.json"

with open(p, "r", encoding="utf-8") as f:
    c = json.load(f)

media = c.setdefault("tools", {}).setdefault("media", {})
audio = media.setdefault("audio", {})
audio["enabled"] = True
audio["maxBytes"] = int(audio.get("maxBytes", 20971520))
audio["echoTranscript"] = bool(audio.get("echoTranscript", True))
audio["models"] = [
    {
        "type": "cli",
        "command": "python3",
        "args": ["/root/.openclaw/bin/elevenlabs_transcribe.py", "{{MediaPath}}"],
        "timeoutSeconds": 120,
    },
    {
        "provider": "openai",
        "model": "gpt-4o-mini-transcribe",
    },
]

with open(p, "w", encoding="utf-8") as f:
    json.dump(c, f, indent=2)

print(f"Updated {p}")
