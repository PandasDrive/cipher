# Project OMEGA

Polyglot decoding system with Java Controller and Python Daemon for cryptographic and encoding operations.

## Quick Start

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Test the System

**Option A: Python Test Script (Easiest)**
```bash
python test_omega.py
```

**Option B: Manual Python Test**
```bash
python -u python/omega_daemon.py
```
Then type: `{"type": "cipher", "algorithm": "caesar", "payload": "KHOOR", "params": {"shift": 3}}`

**Option C: Java Example**
```bash
mvn clean compile
mvn exec:java -Dexec.mainClass="com.agency.omega.OmegaExample"
```

## What's Implemented

### ✅ Phase 1: Cipher Decryption (Fully Implemented)
- **Classical Ciphers**: Caesar, Vigenère, Affine, Rail Fence, Playfair, Atbash
- **Modern Ciphers**: AES (ECB/CBC/GCM), DES, 3DES, Blowfish, Twofish, CAST-128, RC4, ChaCha20
- **Encodings**: Base64, Base32, ASCII85, Hex, Binary, Morse Code
- **Special**: XOR Solver (numpy-optimized), Auto-detection

### 🔜 Phase 2: Stubs Created
- **Signal Processing**: GoldCodes, Kasami, Barker, MSequences, Walsh, PPP
- **Error-Correcting Codes**: Hamming, Polar, Reed-Solomon, BCH, Turbo, LDPC, Golay

## Architecture

- **Java Controller** (`CryptoBridge.java`): Manages Python daemon process, handles JSON I/O
- **Python Daemon** (`omega_daemon.py`): Persistent background service, routes to decoders
- **Communication**: STDIN/STDOUT JSON pipes (unbuffered for low latency)

## Documentation

- **QUICKSTART.md** - Get running in 5 minutes
- **SETUP.md** - Detailed setup and usage guide
- **test_omega.py** - Automated test suite
- **OmegaExample.java** - Java usage example

## Example Usage

### Python (Direct)
```python
import subprocess
import json

daemon = subprocess.Popen(
    ["python", "-u", "python/omega_daemon.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE
)

request = {
    "type": "cipher",
    "algorithm": "caesar",
    "payload": "KHOOR",
    "params": {"shift": 3}
}

daemon.stdin.write((json.dumps(request) + "\n").encode())
daemon.stdin.flush()
response = json.loads(daemon.stdout.readline())
print(response)  # {"status": "success", "result": "HELLO"}
```

### Java
```java
CryptoBridge bridge = new CryptoBridge();
bridge.start();

Map<String, Object> params = new HashMap<>();
params.put("shift", 3);
String result = bridge.decode("cipher", "caesar", "KHOOR", params);
// result = "HELLO"

bridge.stop();
```

## Requirements

- Python 3.11+
- Java 11+
- Maven 3.6+

## License

Project OMEGA - Government/Enterprise Use
