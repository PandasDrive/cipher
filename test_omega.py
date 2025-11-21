#!/usr/bin/env python3
"""
Simple test script for Project OMEGA daemon.
Tests various cipher decoders interactively.
"""

import json
import subprocess
import sys
from typing import Dict, Any


def send_request(daemon_process, request: Dict[str, Any]) -> Dict[str, Any]:
    """Send a request to the daemon and get response."""
    request_json = json.dumps(request) + "\n"
    daemon_process.stdin.write(request_json.encode('utf-8'))
    daemon_process.stdin.flush()
    
    # Read response
    response_line = daemon_process.stdout.readline()
    if not response_line:
        return {"status": "error", "message": "No response from daemon"}
    
    try:
        return json.loads(response_line.decode('utf-8'))
    except json.JSONDecodeError as e:
        return {"status": "error", "message": f"Invalid JSON response: {str(e)}"}


def test_caesar():
    """Test Caesar cipher decoder."""
    print("\n=== Testing Caesar Cipher ===")
    request = {
        "type": "cipher",
        "algorithm": "caesar",
        "payload": "KHOOR ZRUOG",
        "params": {"shift": 3}
    }
    return request


def test_base64():
    """Test Base64 decoder."""
    print("\n=== Testing Base64 Decoder ===")
    request = {
        "type": "cipher",
        "algorithm": "base64",
        "payload": "SGVsbG8gV29ybGQh",
        "params": {}
    }
    return request


def test_hex():
    """Test Hex decoder."""
    print("\n=== Testing Hex Decoder ===")
    request = {
        "type": "cipher",
        "algorithm": "hex",
        "payload": "48656c6c6f20576f726c64",
        "params": {}
    }
    return request


def test_morse():
    """Test Morse code decoder."""
    print("\n=== Testing Morse Code Decoder ===")
    request = {
        "type": "cipher",
        "algorithm": "morse",
        "payload": ".... . .-.. .-.. --- / .-- --- .-. .-.. -..",
        "params": {}
    }
    return request


def test_vigenere():
    """Test Vigenère cipher decoder."""
    print("\n=== Testing Vigenère Cipher ===")
    request = {
        "type": "cipher",
        "algorithm": "vigenere",
        "payload": "LXFOPVEFRNHR",
        "params": {"key": "LEMON"}
    }
    return request


def test_atbash():
    """Test Atbash cipher decoder."""
    print("\n=== Testing Atbash Cipher ===")
    request = {
        "type": "cipher",
        "algorithm": "atbash",
        "payload": "GSV XLFIRM",
        "params": {}
    }
    return request


def main():
    """Run all tests."""
    print("Starting Project OMEGA Daemon Test Suite")
    print("=" * 50)
    
    # Start the daemon
    try:
        daemon = subprocess.Popen(
            [sys.executable, "-u", "python/omega_daemon.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            bufsize=0
        )
        print("Daemon started successfully")
    except Exception as e:
        print(f"Failed to start daemon: {e}")
        return
    
    # Run tests
    tests = [
        test_caesar,
        test_base64,
        test_hex,
        test_morse,
        test_vigenere,
        test_atbash
    ]
    
    results = []
    for test_func in tests:
        try:
            request = test_func()
            print(f"Request: {json.dumps(request, indent=2)}")
            
            response = send_request(daemon, request)
            print(f"Response: {json.dumps(response, indent=2)}")
            
            if response.get("status") == "success":
                print(f"✓ SUCCESS: {response.get('result', '')[:50]}")
            else:
                print(f"✗ FAILED: {response.get('message', 'Unknown error')}")
            
            results.append((test_func.__name__, response.get("status") == "success"))
            
        except Exception as e:
            print(f"✗ ERROR in {test_func.__name__}: {e}")
            results.append((test_func.__name__, False))
    
    # Cleanup
    daemon.terminate()
    daemon.wait(timeout=5)
    
    # Summary
    print("\n" + "=" * 50)
    print("Test Summary:")
    passed = sum(1 for _, success in results if success)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    
    for name, success in results:
        status = "✓" if success else "✗"
        print(f"  {status} {name}")


if __name__ == "__main__":
    main()

