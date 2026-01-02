#!/usr/bin/env python3
"""
Test script to validate BillingParadise Marketing AI setup.
Run this to ensure all components are properly configured.
"""

import sys
import subprocess
import requests
import json
from time import sleep

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'

def print_header(text):
    print(f"\n{Colors.BLUE}{'='*60}{Colors.RESET}")
    print(f"{Colors.BLUE}{text}{Colors.RESET}")
    print(f"{Colors.BLUE}{'='*60}{Colors.RESET}")

def print_success(text):
    print(f"{Colors.GREEN}✓ {text}{Colors.RESET}")

def print_error(text):
    print(f"{Colors.RED}✗ {text}{Colors.RESET}")

def print_warning(text):
    print(f"{Colors.YELLOW}⚠ {text}{Colors.RESET}")

def test_ollama():
    print_header("Testing Ollama Connection")
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json().get('models', [])
            if models:
                print_success("Ollama is running")
                for model in models:
                    model_name = model.get('name', 'Unknown')
                    print(f"  - Model found: {model_name}")
                if any('qwen' in m.get('name', '').lower() for m in models):
                    print_success("qwen:0.5b model is available")
                else:
                    print_warning("gemma3:1b model not found. Run: ollama pull gemma3:1b")
                return True
            else:
                print_error("No models found in Ollama. Run: ollama pull gemma3:1b")
                return False
        else:
            print_error(f"Ollama returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print_error("Cannot connect to Ollama on http://localhost:11434")
        print_warning("Make sure Ollama is running: ollama serve")
        return False
    except Exception as e:
        print_error(f"Ollama test failed: {str(e)}")
        return False

def test_backend():
    print_header("Testing Backend API")
    
    # Test health endpoint
    print("Testing /api/health endpoint...")
    try:
        response = requests.get("http://localhost:5000/api/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print_success("Backend is running")
            if data.get('ollama') == 'connected':
                print_success("Backend is connected to Ollama")
                return True
            else:
                print_warning(f"Ollama connection status: {data.get('ollama')}")
                return False
        else:
            print_error(f"Backend returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print_error("Cannot connect to backend on http://localhost:5000")
        print_warning("Make sure backend is running: python backend/main.py")
        return False
    except Exception as e:
        print_error(f"Backend test failed: {str(e)}")
        return False

def test_search_api():
    print_header("Testing Search API")
    try:
        payload = {"query": "What is medical coding"}
        response = requests.post(
            "http://localhost:5000/api/search",
            json=payload,
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print_success("Search API is working")
                result = data.get('data', {})
                print(f"  - Primary URL: {result.get('primaryUrl', 'None')}")
                if result.get('content'):
                    content_preview = result['content'][:100] + "..."
                    print(f"  - Content found: {content_preview}")
                return True
            else:
                print_error("Search returned success=false")
                return False
        else:
            print_error(f"Search API returned status {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Search API test failed: {str(e)}")
        return False

def test_generate_api():
    print_header("Testing Generate (AI Response) API")
    try:
        payload = {
            "message": "Explain RCM briefly",
            "category": "Healthcare RCM",
            "history": [],
            "searchContext": None
        }
        response = requests.post(
            "http://localhost:5000/api/generate",
            json=payload,
            timeout=30
        )
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print_success("Generate API is working")
                response_text = data.get('data', '')
                print(f"  - Response length: {len(response_text)} characters")
                print(f"  - Response preview: {response_text[:150]}...")
                
                # Check if response includes marketing angle
                if 'BillingParadise' in response_text or 'billing' in response_text.lower():
                    print_success("Response includes marketing angle")
                else:
                    print_warning("Response might not include marketing messaging")
                
                return True
            else:
                print_error("Generate returned success=false")
                print(f"  Error: {data.get('error')}")
                return False
        else:
            print_error(f"Generate API returned status {response.status_code}")
            return False
    except requests.exceptions.Timeout:
        print_error("Generate API timed out (30 seconds)")
        print_warning("Check if Ollama is responsive: curl http://localhost:11434/api/tags")
        return False
    except Exception as e:
        print_error(f"Generate API test failed: {str(e)}")
        return False

def main():
    print(f"{Colors.BLUE}")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║     BillingParadise Marketing AI - Validation Test Suite    ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print(f"{Colors.RESET}")
    
    results = []
    
    # Run tests
    results.append(("Ollama Connection", test_ollama()))
    sleep(1)
    results.append(("Backend API", test_backend()))
    sleep(1)
    results.append(("Search API", test_search_api()))
    sleep(2)
    results.append(("Generate (AI) API", test_generate_api()))
    
    # Summary
    print_header("Test Summary")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = f"{Colors.GREEN}PASS{Colors.RESET}" if result else f"{Colors.RED}FAIL{Colors.RESET}"
        print(f"{status} - {test_name}")
    
    print(f"\n{Colors.BLUE}Total: {passed}/{total} tests passed{Colors.RESET}")
    
    if passed == total:
        print_success("\n🎉 All systems operational! Ready for chatting.\n")
        return 0
    elif passed >= 3:
        print_warning("\n⚠️  Most systems working. Check warnings above.\n")
        return 1
    else:
        print_error("\n❌ Some critical systems are not working. Check errors above.\n")
        return 2

if __name__ == "__main__":
    sys.exit(main())
