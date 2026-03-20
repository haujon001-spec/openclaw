# Voice Setup Configuration - March 18, 2026

## Status Summary

### ✅ COMPLETED
- **Primary Model**: MiniMax M2.5 via OpenRouter
- **TTS (Text-to-Speech)**: ElevenLabs configured
  - Auto mode: `always` (all bot responses generate voice)
  - Provider: ElevenLabs (eleven_multilingual_v2)
  - Voice ID: JBFqnCBsd6RMkjVDRZzb
  - API Key: Configured in env.ELEVENLABS_API_KEY

### ⚠️ PENDING
- **STT (Speech-to-Text)**: Not yet functional
  - ElevenLabs scribe_v2 API key is available
  - Need to identify proper OpenClaw config schema for STT

### 🔧 Gateway Status
- Runtime: Running (pid 239403)
- Listening: 127.0.0.1:18789
- Config: Valid (no schema errors)

---

## Configuration Applied

### File: `/root/.openclaw/openclaw.json`

```json
{
  "messages": {
    "tts": {
      "auto": "always",
      "provider": "elevenlabs",
      "elevenlabs": {
        "apiKey": "sk_a1a05822613f4a26b3ab3c5635fac2182ba7f081b91c09eb",
        "baseUrl": "https://api.elevenlabs.io",
        "voiceId": "JBFqnCBsd6RMkjVDRZzb",
        "modelId": "eleven_multilingual_v2",
        "voiceSettings": {
          "stability": 0.5,
          "similarityBoost": 0.75
        }
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "openrouter/minimax/MiniMax-M2.5"
      },
      "models": {
        "openrouter/minimax/MiniMax-M2.5": {
          "alias": "MiniMax M2.5"
        }
      }
    }
  },
  "env": {
    "ELEVENLABS_API_KEY": "sk_a1a05822613f4a26b3ab3c5635fac2182ba7f081b91c09eb",
    "OPENROUTER_API_KEY": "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"
  }
}
```

---

## What Works Now

### Text-to-Speech (TTS)
When you send a message to the bot:
1. Bot processes with MiniMax M2.5
2. Response text is automatically converted to speech
3. Audio sent to Telegram as a voice note
4. Uses ElevenLabs voice ID: JBFqnCBsd6RMkjVDRZzb

### Try It
- Send any message to @AI_OpenClaw_hau
- You should receive a voice response (in addition to text)

---

## What's Missing

### Speech-to-Text (STT)
When you send a voice message:
- ❌ Bot receives it but cannot transcribe
- ❌ Shows error: "Unfortunately I don't have access to a transcription service"

**Investigation needed**: OpenClaw v2026.3.8 may not have STT config exposed in the same way as TTS, or may require a different config section or provider integration.

---

## API Keys Used
- **OpenRouter**: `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`
- **ElevenLabs**: `sk_a1a05822613f4a26b3ab3c5635fac2182ba7f081b91c09eb`
- **Model**: MiniMax M2.5 (195k context, strong coding & agent capability)
- **Voice**: JBFqnCBsd6RMkjVDRZzb (ElevenLabs default)

---

## References
- OpenClaw TTS Docs: https://docs.openclaw.ai/tts
- ElevenLabs STT API: https://elevenlabs.io/docs/developers/guides/cookbooks/speech-to-text/quickstart
- ElevenLabs TTS API: https://elevenlabs.io/docs/api-reference/text-to-speech

---

## Next Steps
1. ✅ TTS works - test by sending regular message
2. ⏳ Find STT config schema or alternative provider
3. ⏳ Enable voice message transcription
