"""CAST-128 cipher decoder using PyCryptodome."""

from typing import Dict, Any
import base64
from Crypto.Cipher import CAST
from Crypto.Util.Padding import unpad
from ...base import BaseDecoder


class CAST128Decoder(BaseDecoder):
    """Decodes CAST-128 cipher."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode CAST-128 cipher.
        
        Params:
            key: Encryption key (5-16 bytes, hex string or base64)
            mode: 'ecb' or 'cbc' (default: 'cbc')
            iv: Initialization vector for CBC mode (8 bytes, hex string or base64)
        """
        try:
            if 'key' not in params:
                return {"status": "error", "message": "Key parameter required for CAST-128"}
            
            key = self._parse_bytes(params['key'])
            if len(key) < 5 or len(key) > 16:
                return {"status": "error", "message": "CAST-128 key must be 5-16 bytes"}
            
            mode = params.get('mode', 'cbc').lower()
            ciphertext = self._parse_bytes(payload)
            
            if mode == 'ecb':
                cipher = CAST.new(key, CAST.MODE_ECB)
                plaintext = unpad(cipher.decrypt(ciphertext), CAST.block_size)
            elif mode == 'cbc':
                if 'iv' not in params:
                    return {"status": "error", "message": "IV parameter required for CAST-128-CBC"}
                iv = self._parse_bytes(params['iv'])
                if len(iv) != 8:
                    return {"status": "error", "message": "CAST-128 IV must be exactly 8 bytes"}
                cipher = CAST.new(key, CAST.MODE_CBC, iv)
                plaintext = unpad(cipher.decrypt(ciphertext), CAST.block_size)
            else:
                return {"status": "error", "message": f"Unsupported CAST-128 mode: {mode}"}
            
            result = plaintext.decode('utf-8', errors='replace')
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": f"CAST-128 decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be CAST-128 encrypted."""
        try:
            data = self._parse_bytes(payload)
            if len(data) % 8 == 0 and len(data) >= 8:
                return "cast128"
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

