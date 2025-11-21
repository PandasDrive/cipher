# Project OMEGA - Quick Start Guide

## 1. Install Dependencies

### Python
```bash
pip install -r requirements.txt
```

### Java/Maven
```bash
mvn clean compile
```

## 2. Test Python Daemon Directly

### Windows (PowerShell)
```powershell
python -u python/omega_daemon.py
```

### Linux/Mac
```bash
python3 -u python/omega_daemon.py
```

Then type JSON and press Enter:
```json
{"type": "cipher", "algorithm": "caesar", "payload": "KHOOR", "params": {"shift": 3}}
```

Expected response:
```json
{"status": "success", "result": "HELLO"}
```

Press `Ctrl+C` to exit.

## 3. Run Python Test Suite

```bash
python test_omega.py
```

This will automatically start the daemon, run several tests, and show results.

## 4. Run Java Example

### Compile
```bash
mvn clean compile
```

### Run
```bash
mvn exec:java -Dexec.mainClass="com.agency.omega.OmegaExample"
```

Or if you created a JAR:
```bash
mvn clean package
java -cp target/omega-1.0.0.jar com.agency.omega.OmegaExample
```

## 5. Use in Your Own Java Code

```java
import com.agency.omega.CryptoBridge;
import java.util.HashMap;
import java.util.Map;

CryptoBridge bridge = new CryptoBridge();
bridge.start();

Map<String, Object> params = new HashMap<>();
params.put("shift", 3);
String result = bridge.decode("cipher", "caesar", "KHOOR", params);

System.out.println(result); // "HELLO"

bridge.stop();
```

## Common Issues

### Python not found
- Make sure Python 3.11+ is installed and in PATH
- Try `python3` instead of `python` on Linux/Mac

### Maven not found
- Install Maven and ensure it's in PATH
- Verify with `mvn --version`

### Import errors in Python
- Make sure you're running from the project root directory
- Verify all dependencies are installed: `pip list`

### Daemon doesn't respond
- Check that Python daemon is running: `python -u python/omega_daemon.py`
- Verify JSON format is correct (valid JSON, proper structure)
- Check for error messages in daemon output

## Next Steps

- See `SETUP.md` for detailed documentation
- Check available algorithms in `SETUP.md`
- Modify `test_omega.py` to test your own ciphers
- Extend `OmegaExample.java` for your use case

