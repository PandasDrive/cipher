"""Blowfish cipher decoder using PyCryptodome."""

from typing import Dict, Any
import base64
from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import unpad
from ...base import BaseDecoder


class BlowfishDecoder(BaseDecoder):
    """Decodes Blowfish cipher."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode Blowfish cipher.
        
        Params:
            key: Encryption key (4-56 bytes, hex string or base64)
            mode: 'ecb' or 'cbc' (default: 'cbc')
            iv: Initialization vector for CBC mode (8 bytes, hex string or base64)
        """
        try:
            if 'key' not in params:
                return {"status": "error", "message": "Key parameter required for Blowfish"}
            
            key = self._parse_bytes(params['key'])
            if len(key) < 4 or len(key) > 56:
                return {"status": "error", "message": "Blowfish key must be 4-56 bytes"}
            
            mode = params.get('mode', 'cbc').lower()
            ciphertext = self._parse_bytes(payload)
            
            if mode == 'ecb':
                cipher = Blowfish.new(key, Blowfish.MODE_ECB)
                plaintext = unpad(cipher.decrypt(ciphertext), Blowfish.block_size)
            elif mode == 'cbc':
                if 'iv' not in params:
                    return {"status": "error", "message": "IV parameter required for Blowfish-CBC"}
                iv = self._parse_bytes(params['iv'])
                if len(iv) != 8:
                    return {"status": "error", "message": "Blowfish IV must be exactly 8 bytes"}
                cipher = Blowfish.new(key, Blowfish.MODE_CBC, iv)
                plaintext = unpad(cipher.decrypt(ciphertext), Blowfish.block_size)
            else:
                return {"status": "error", "message": f"Unsupported Blowfish mode: {mode}"}
            
            result = plaintext.decode('utf-8', errors='replace')
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": f"Blowfish decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be Blowfish encrypted."""
        try:
            data = self._parse_bytes(payload)
            if len(data) % 8 == 0 and len(data) >= 8:
                return "blowfish"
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

