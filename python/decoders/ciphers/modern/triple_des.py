"""Triple DES (3DES) cipher decoder using PyCryptodome."""

from typing import Dict, Any
import base64
from Crypto.Cipher import DES3
from Crypto.Util.Padding import unpad
from ...base import BaseDecoder


class TripleDESDecoder(BaseDecoder):
    """Decodes Triple DES (3DES) cipher."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode Triple DES cipher.
        
        Params:
            key: Encryption key (16 or 24 bytes, hex string or base64)
            mode: 'ecb' or 'cbc' (default: 'cbc')
            iv: Initialization vector for CBC mode (8 bytes, hex string or base64)
        """
        try:
            if 'key' not in params:
                return {"status": "error", "message": "Key parameter required for 3DES"}
            
            key = self._parse_bytes(params['key'])
            if len(key) not in [16, 24]:
                return {"status": "error", "message": "3DES key must be 16 or 24 bytes"}
            
            mode = params.get('mode', 'cbc').lower()
            ciphertext = self._parse_bytes(payload)
            
            if mode == 'ecb':
                cipher = DES3.new(key, DES3.MODE_ECB)
                plaintext = unpad(cipher.decrypt(ciphertext), DES3.block_size)
            elif mode == 'cbc':
                if 'iv' not in params:
                    return {"status": "error", "message": "IV parameter required for 3DES-CBC"}
                iv = self._parse_bytes(params['iv'])
                if len(iv) != 8:
                    return {"status": "error", "message": "3DES IV must be exactly 8 bytes"}
                cipher = DES3.new(key, DES3.MODE_CBC, iv)
                plaintext = unpad(cipher.decrypt(ciphertext), DES3.block_size)
            else:
                return {"status": "error", "message": f"Unsupported 3DES mode: {mode}"}
            
            result = plaintext.decode('utf-8', errors='replace')
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": f"3DES decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be 3DES encrypted."""
        try:
            data = self._parse_bytes(payload)
            if len(data) % 8 == 0 and len(data) >= 8:
                return "triple_des"
        except:
            pass
        return ""
    
    def _parse_bytes(self, data: str) -> bytes:
        """Parse hex string or base64 string to bytes."""
        data = data.strip()
        try:
            if len(data) % 2 == 0:
                return bytes.fromhex(data)
        except:
            pass
        try:
            return base64.b64decode(data)
        except:
            pass
        return data.encode('utf-8')

