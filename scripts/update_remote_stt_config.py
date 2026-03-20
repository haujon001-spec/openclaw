#!/usr/bin/env python3
import json

p = "/root/.openclaw/openclaw.json"
SUNNY_VOICE_ID = "21m00Tcm4TlvDq8ikWAM"  # Rachel (female)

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

# Configure Telegram voice replies via ElevenLabs TTS.
messages = c.setdefault("messages", {})
tts = messages.setdefault("tts", {})
tts["auto"] = "always"
tts["provider"] = "elevenlabs"
elevenlabs = tts.setdefault("elevenlabs", {})
elevenlabs["baseUrl"] = elevenlabs.get("baseUrl", "https://api.elevenlabs.io")
elevenlabs["modelId"] = elevenlabs.get("modelId", "eleven_multilingual_v2")
elevenlabs["voiceId"] = SUNNY_VOICE_ID
voice_settings = elevenlabs.setdefault("voiceSettings", {})
voice_settings.setdefault("stability", 0.5)
voice_settings.setdefault("similarityBoost", 0.75)

# Keep key in both locations for compatibility with different adapters.
env = c.setdefault("env", {})
api_key = str(elevenlabs.get("apiKey") or env.get("ELEVENLABS_API_KEY") or "").strip()
if api_key:
    elevenlabs["apiKey"] = api_key
    env["ELEVENLABS_API_KEY"] = api_key

with open(p, "w", encoding="utf-8") as f:
    json.dump(c, f, indent=2)

print(f"Updated {p}")
print(f"TTS voiceId: {c['messages']['tts']['elevenlabs']['voiceId']}")
