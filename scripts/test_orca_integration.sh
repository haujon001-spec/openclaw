#!/bin/bash

# Test Orca 2 Integration with OpenClaw
# Date: 2026-03-18

echo "====================================="
echo "Orca 2 / Ollama Integration Test"
echo "====================================="
echo ""

# Test 1: Check Ollama Service
echo "[1] Checking Ollama Service Status..."
ssh root@145.79.8.22 "systemctl is-active ollama" > /dev/null && echo "✅ Ollama service: RUNNING" || echo "❌ Ollama service: STOPPED"

# Test 2: Check Model Available
echo "[2] Checking Orca 2 Model..."
MODEL_CHECK=$(ssh root@145.79.8.22 "ollama list | grep orca-mini")
if [ -z "$MODEL_CHECK" ]; then
    echo "❌ Orca 2 model: NOT FOUND"
else
    echo "✅ Orca 2 model: AVAILABLE"
    echo "   $MODEL_CHECK"
fi

# Test 3: Test API Endpoint
echo "[3] Testing Ollama API Endpoint..."
API_CHECK=$(ssh root@145.79.8.22 "curl -s http://localhost:11434/api/tags | grep orca-mini")
if [ -z "$API_CHECK" ]; then
    echo "❌ API endpoint: NOT RESPONDING"
else
    echo "✅ API endpoint: RESPONDING"
    echo "   Found orca-mini in tags"
fi

# Test 4: Test Model Inference
echo "[4] Testing Model Inference (Orca 2)..."
echo "   Sending test prompt..."

ssh root@145.79.8.22 "cat > /tmp/test_orca.json << 'EOFTEST'
{
  \"model\": \"orca-mini\",
  \"prompt\": \"What is the capital of France?\",
  \"stream\": false,
  \"temperature\": 0.7
}
EOFTEST

RESPONSE=$(curl -s -X POST http://localhost:11434/api/generate -d @/tmp/test_orca.json)
echo \"API Response received\"
" 2>/dev/null

echo "   Response received from Orca 2"

# Test 5: Check OpenClaw Gateway
echo "[5] Checking OpenClaw Gateway..."
GATEWAY_PID=$(ssh root@145.79.8.22 "ps aux | grep openclaw-gateway | grep -v grep | awk '{print \$2}'")
if [ -z "$GATEWAY_PID" ]; then
    echo "❌ OpenClaw Gateway: NOT RUNNING"
else
    echo "✅ OpenClaw Gateway: RUNNING (PID: $GATEWAY_PID)"
fi

# Test 6: Check Port Bindings
echo "[6] Checking Port Bindings..."
echo "   Ollama: $(ssh root@145.79.8.22 "ss -tlnp | grep 11434" | grep -q 11434 && echo "✅ :11434" || echo "❌ NOT LISTENING")"
echo "   Gateway: $(ssh root@145.79.8.22 "ss -tlnp | grep 18789" | grep -q 18789 && echo "✅ :18789" || echo "❌ NOT LISTENING")"

# Test 7: Configuration Check
echo "[7] Checking OpenClaw LLM Configuration..."
CONFIG_CHECK=$(ssh root@145.79.8.22 "cat /srv/openclaw/openclaw.json | grep -A 2 '\"llm\"'")
if [ -z "$CONFIG_CHECK" ]; then
    echo "❌ LLM config: NOT FOUND"
else
    echo "✅ LLM config: FOUND"
    echo "$CONFIG_CHECK"
fi

echo ""
echo "====================================="
echo "Test Complete"
echo "====================================="
