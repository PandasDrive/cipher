"""ChaCha20 cipher decoder using PyCryptodome."""

from typing import Dict, Any
import base64
from Crypto.Cipher import ChaCha20
from ...base import BaseDecoder


class ChaCha20Decoder(BaseDecoder):
    """Decodes ChaCha20 cipher (stream cipher)."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode ChaCha20 cipher.
        
        Params:
            key: Encryption key (32 bytes, hex string or base64)
            nonce: Nonce (12 bytes, hex string or base64)
        """
        try:
            if 'key' not in params:
                return {"status": "error", "message": "Key parameter required for ChaCha20"}
            if 'nonce' not in params:
                return {"status": "error", "message": "Nonce parameter required for ChaCha20"}
            
            key = self._parse_bytes(params['key'])
            if len(key) != 32:
                return {"status": "error", "message": "ChaCha20 key must be exactly 32 bytes"}
            
            nonce = self._parse_bytes(params['nonce'])
            if len(nonce) != 12:
                return {"status": "error", "message": "ChaCha20 nonce must be exactly 12 bytes"}
            
            ciphertext = self._parse_bytes(payload)
            
            cipher = ChaCha20.new(key=key, nonce=nonce)
            plaintext = cipher.decrypt(ciphertext)
            result = plaintext.decode('utf-8', errors='replace')
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": f"ChaCha20 decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be ChaCha20 encrypted."""
        try:
            data = self._parse_bytes(payload)
            if len(data) > 0:
                return "chacha20"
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

