#!/usr/bin/env python3
import json
import mimetypes
import os
import sys
import urllib.request
import uuid

API_URL = os.environ.get("ELEVENLABS_STT_URL", "https://api.elevenlabs.io/v1/speech-to-text")
MODEL_ID = os.environ.get("ELEVENLABS_STT_MODEL", "scribe_v1")
LANGUAGE_CODE = os.environ.get("ELEVENLABS_STT_LANGUAGE", "").strip()


def read_api_key() -> str:
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if key:
        return key
    cfg = "/root/.openclaw/openclaw.json"
    try:
        with open(cfg, "r", encoding="utf-8") as f:
            c = json.load(f)
        env = c.get("env", {}) if isinstance(c, dict) else {}
        return str(env.get("ELEVENLABS_API_KEY", "")).strip()
    except Exception:
        return ""


def multipart_body(file_path: str, model_id: str, language_code: str):
    boundary = "----openclaw-elevenlabs-" + uuid.uuid4().hex
    file_name = os.path.basename(file_path)
    ctype = mimetypes.guess_type(file_name)[0] or "application/octet-stream"

    with open(file_path, "rb") as f:
        file_bytes = f.read()

    parts = []

    def add_field(name: str, value: str):
        parts.append(f"--{boundary}\r\n".encode())
        parts.append(f"Content-Disposition: form-data; name=\"{name}\"\r\n\r\n".encode())
        parts.append(value.encode())
        parts.append(b"\r\n")

    add_field("model_id", model_id)
    if language_code:
        add_field("language_code", language_code)

    parts.append(f"--{boundary}\r\n".encode())
    parts.append(
        (
            f"Content-Disposition: form-data; name=\"file\"; filename=\"{file_name}\"\r\n"
            f"Content-Type: {ctype}\r\n\r\n"
        ).encode()
    )
    parts.append(file_bytes)
    parts.append(b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())

    body = b"".join(parts)
    return boundary, body


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: elevenlabs_transcribe.py <audio_path>", file=sys.stderr)
        return 2

    file_path = sys.argv[1]
    if not os.path.isfile(file_path):
        print(f"File not found: {file_path}", file=sys.stderr)
        return 2

    api_key = read_api_key()
    if not api_key:
        print("ELEVENLABS_API_KEY not found in env or /root/.openclaw/openclaw.json env", file=sys.stderr)
        return 3

    boundary, body = multipart_body(file_path, MODEL_ID, LANGUAGE_CODE)

    req = urllib.request.Request(API_URL, method="POST", data=body)
    req.add_header("xi-api-key", api_key)
    req.add_header("Content-Type", f"multipart/form-data; boundary={boundary}")
    req.add_header("Accept", "application/json")

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
    except Exception as e:
        print(f"ElevenLabs request failed: {e}", file=sys.stderr)
        return 4

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        print("ElevenLabs returned non-JSON response", file=sys.stderr)
        return 5

    text = ""
    if isinstance(data, dict):
        text = str(data.get("text") or data.get("transcript") or "").strip()

    if not text:
        print(json.dumps(data, ensure_ascii=True), file=sys.stderr)
        return 6

    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
