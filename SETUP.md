# Project OMEGA - Setup and Usage Guide

## Prerequisites

1. **Python 3.11+** - Required for the daemon
2. **Java 11+** - Required for the Java bridge
3. **Maven** - For building the Java project

## Setup Instructions

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or if you prefer a virtual environment:

```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

pip install -r requirements.txt
```

### Step 2: Build Java Project

```bash
mvn clean compile
```

Or to create a JAR:

```bash
mvn clean package
```

## Usage

### Option 1: Test Python Daemon Directly

You can test the Python daemon directly via command line:

```bash
# Start the daemon (it will wait for JSON input on STDIN)
python -u python/omega_daemon.py
```

Then type JSON requests like:
```json
{"type": "cipher", "algorithm": "caesar", "payload": "KHOOR", "params": {"shift": 3}}
```

Press Enter after each JSON line. The daemon will respond with JSON on STDOUT.

### Option 2: Use Java Bridge

Create a Java application that uses `CryptoBridge`:

```java
import com.agency.omega.CryptoBridge;
import java.util.HashMap;
import java.util.Map;

public class OmegaExample {
    public static void main(String[] args) {
        CryptoBridge bridge = new CryptoBridge();
        
        try {
            // Start the daemon
            bridge.start();
            
            // Decode a Caesar cipher
            Map<String, Object> params = new HashMap<>();
            params.put("shift", 3);
            String result = bridge.decode("cipher", "caesar", "KHOOR", params);
            System.out.println("Result: " + result);
            
            // Decode Base64
            result = bridge.decode("cipher", "base64", "SGVsbG8gV29ybGQ=", new HashMap<>());
            System.out.println("Result: " + result);
            
        } catch (Exception e) {
            e.printStackTrace();
        } finally {
            bridge.stop();
        }
    }
}
```

### Option 3: Interactive Python Test Script

See `test_omega.py` for an interactive test script.

## Available Algorithms

### Classical Ciphers
- `caesar` - Caesar cipher (shift cipher)
- `vigenere` - Vigenère cipher
- `affine` - Affine cipher
- `rail_fence` - Rail Fence cipher
- `playfair` - Playfair cipher
- `atbash` - Atbash cipher

### Modern Ciphers
- `aes` - AES (modes: ecb, cbc, gcm)
- `des` - DES
- `triple_des` or `3des` - Triple DES
- `blowfish` - Blowfish
- `twofish` - Twofish (stub)
- `cast128` or `cast` - CAST-128
- `rc4` - RC4
- `chacha20` - ChaCha20

### Encodings
- `base64` - Base64 encoding
- `base32` - Base32 encoding
- `ascii85` - ASCII85 encoding
- `hex` - Hexadecimal
- `binary` - Binary encoding
- `morse` - Morse code

### Special
- `xor` - XOR cipher solver (brute force)

## JSON Request Format

```json
{
  "type": "cipher",
  "algorithm": "caesar",
  "payload": "encoded_string",
  "params": {
    "shift": 3,
    "key": "...",
    "mode": "cbc",
    "iv": "..."
  }
}
```

## JSON Response Format

**Success:**
```json
{
  "status": "success",
  "result": "decoded_string"
}
```

**Error:**
```json
{
  "status": "error",
  "message": "Error description"
}
```

## Examples

### Caesar Cipher
```json
{"type": "cipher", "algorithm": "caesar", "payload": "KHOOR", "params": {"shift": 3}}
```

### Base64
```json
{"type": "cipher", "algorithm": "base64", "payload": "SGVsbG8gV29ybGQ=", "params": {}}
```

### AES-CBC
```json
{
  "type": "cipher",
  "algorithm": "aes",
  "payload": "base64_encoded_ciphertext",
  "params": {
    "key": "hex_or_base64_key",
    "mode": "cbc",
    "iv": "hex_or_base64_iv"
  }
}
```

### XOR Solver (auto-detect key)
```json
{"type": "cipher", "algorithm": "xor", "payload": "hex_or_base64_ciphertext", "params": {}}
```

