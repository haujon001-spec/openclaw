# Todo List - 20MAR2026

## Completed
- ElevenLabs STT adapter connected for voice transcription flow.
- ElevenLabs TTS configured for Telegram voice replies.
- Sunny voice switched to female profile (Rachel voiceId: 21m00Tcm4TlvDq8ikWAM).
- OpenClaw gateway reloaded using supervised commands.
- Remote STT configuration script updated to include TTS defaults.

## In Progress
- End-to-end Telegram voice QA for John -> Sunny voice conversation.

## Next Actions
- Send Telegram voice message and confirm transcript + female voice audio reply.
- If needed, tune voice settings (stability/similarityBoost) for Sunny tone.
- Add automated smoke test for ElevenLabs TTS endpoint from VPS.

## Notes
- Active runtime config path is /root/.openclaw/openclaw.json.
- Keep secrets in env and secrets/ only; avoid hardcoding in tracked files.
