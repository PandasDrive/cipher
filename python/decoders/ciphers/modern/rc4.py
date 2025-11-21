"""RC4 cipher decoder using PyCryptodome."""

from typing import Dict, Any
import base64
from Crypto.Cipher import ARC4
from ...base import BaseDecoder


class RC4Decoder(BaseDecoder):
    """Decodes RC4 cipher (stream cipher)."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode RC4 cipher.
        
        Params:
            key: Encryption key (hex string or base64)
        """
        try:
            if 'key' not in params:
                return {"status": "error", "message": "Key parameter required for RC4"}
            
            key = self._parse_bytes(params['key'])
            ciphertext = self._parse_bytes(payload)
            
            cipher = ARC4.new(key)
            plaintext = cipher.decrypt(ciphertext)
            result = plaintext.decode('utf-8', errors='replace')
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": f"RC4 decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be RC4 encrypted."""
        # RC4 is a stream cipher, so any length is possible
        try:
            data = self._parse_bytes(payload)
            if len(data) > 0:
                return "rc4"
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

