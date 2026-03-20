#!/usr/bin/env python3
"""
Test Orca 2 Integration with OpenClaw
Date: 2026-03-18
"""

import requests
import json
import sys
from datetime import datetime

class OrcaIntegrationTest:
    def __init__(self, vps_host="145.79.8.22"):
        self.vps_host = vps_host
        self.ollama_url = f"http://{vps_host}:11434"  # Will use SSH tunnel if needed
        self.results = []
        
    def test_ollama_health(self):
        """Test if Ollama is accessible"""
        print("[1] Testing Ollama Service Health...")
        try:
            # Need to tunnel through SSH first
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                models = data.get("models", [])
                print(f"✅ Ollama responding - {len(models)} model(s) available")
                self.results.append(("Ollama Health", "PASS"))
                return True
            else:
                print(f"❌ Ollama returned {response.status_code}")
                self.results.append(("Ollama Health", "FAIL"))
                return False
        except Exception as e:
            print(f"❌ Cannot reach Ollama: {str(e)}")
            print("   Note: Need SSH tunnel or network access to 145.79.8.22:11434")
            self.results.append(("Ollama Health", "SKIP"))
            return False
    
    def test_orca_model(self):
        """Test if Orca 2 model is available"""
        print("[2] Checking Orca 2 Model...")
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                models = [m["name"] for m in data.get("models", [])]
                orca_found = any("orca" in m.lower() for m in models)
                
                if orca_found:
                    print(f"✅ Orca 2 model found: {[m for m in models if 'orca' in m.lower()]}")
                    self.results.append(("Orca Model", "PASS"))
                    return True
                else:
                    print(f"❌ Orca 2 not found. Available: {models}")
                    self.results.append(("Orca Model", "FAIL"))
                    return False
        except Exception as e:
            print(f"❌ Error checking models: {str(e)}")
            self.results.append(("Orca Model", "SKIP"))
            return False
    
    def test_inference(self):
        """Test Orca 2 inference capability"""
        print("[3] Testing Orca 2 Inference...")
        try:
            payload = {
                "model": "orca-mini",
                "prompt": "Explain machine learning in one sentence.",
                "stream": False,
                "temperature": 0.7
            }
            
            response = requests.post(
                "http://localhost:11434/api/generate",
                json=payload,
                timeout=60  # Inference takes time
            )
            
            if response.status_code == 200:
                data = response.json()
                generated_text = data.get("response", "").strip()
                
                if generated_text:
                    print(f"✅ Inference successful")
                    print(f"   Prompt: {payload['prompt']}")
                    print(f"   Response: {generated_text[:100]}...")
                    self.results.append(("Orca Inference", "PASS"))
                    return True
                else:
                    print(f"❌ No response from model")
                    self.results.append(("Orca Inference", "FAIL"))
                    return False
            else:
                print(f"❌ API returned {response.status_code}")
                self.results.append(("Orca Inference", "FAIL"))
                return False
                
        except Exception as e:
            print(f"❌ Inference test failed: {str(e)}")
            self.results.append(("Orca Inference", "SKIP"))
            return False
    
    def test_openclaw_config(self):
        """Test if OpenClaw config includes LLM settings"""
        print("[4] Checking OpenClaw LLM Configuration...")
        try:
            with open("/srv/openclaw/openclaw.json", "r") as f:
                config = json.load(f)
                
            llm_config = config.get("llm", {})
            
            if llm_config.get("provider") == "ollama":
                print(f"✅ LLM Provider: Ollama")
                print(f"   Model: {llm_config.get('model')}")
                print(f"   URL: {llm_config.get('base_url')}")
                self.results.append(("OpenClaw Config", "PASS"))
                return True
            else:
                print(f"❌ LLM Config not properly set")
                print(f"   Current config: {llm_config}")
                self.results.append(("OpenClaw Config", "FAIL"))
                return False
                
        except Exception as e:
            print(f"❌ Cannot read config: {str(e)}")
            self.results.append(("OpenClaw Config", "SKIP"))
            return False
    
    def print_summary(self):
        """Print test summary"""
        print("\n" + "="*50)
        print("TEST SUMMARY")
        print("="*50)
        
        for test_name, result in self.results:
            status_icon = "✅" if result == "PASS" else "❌" if result == "FAIL" else "⏭️"
            print(f"{status_icon} {test_name:.<40} {result}")
        
        passed = sum(1 for _, r in self.results if r == "PASS")
        total = len(self.results)
        
        print("="*50)
        print(f"Result: {passed}/{total} tests passed")
        print("="*50)

def main():
    print("\n" + "="*50)
    print("OPENCLAW ORCA 2 INTEGRATION TEST")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*50 + "\n")
    
    tester = OrcaIntegrationTest()
    
    # Note about SSH tunnel
    print("📌 NOTE: For this test to work locally, you need an SSH tunnel:")
    print("   ssh -L 11434:localhost:11434 root@145.79.8.22")
    print("   Run in another terminal, then try this test again.\n")
    
    # Run tests
    tester.test_ollama_health()
    tester.test_orca_model()
    tester.test_inference()
    tester.test_openclaw_config()
    
    # Print summary
    tester.print_summary()

if __name__ == "__main__":
    main()
