#!/usr/bin/env python3
import json
import subprocess
import paramiko

# Connect to VPS and configure audio
ssh_cmd = [
    "ssh", "root@145.79.8.22",
    "python3 -c \"import json; c=json.load(open('/root/.openclaw/openclaw.json')); c['tools']={'media':{'audio':{'enabled':True,'maxBytes':20971520,'echoTranscript':True,'models':[{'provider':'openai','model':'gpt-4o-mini-transcribe'}]}}}; json.dump(c, open('/root/.openclaw/openclaw.json','w'), indent=2); print('✓ Audio STT configured')\""
]

result = subprocess.run(ssh_cmd, capture_output=True, text=True)
print(result.stdout)
if result.stderr:
    print("Error:", result.stderr)
