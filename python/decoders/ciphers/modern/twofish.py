"""Twofish cipher decoder using PyCryptodome."""

from typing import Dict, Any
import base64
from Crypto.Cipher import _mode_ecb, _mode_cbc
from Crypto.Util.Padding import unpad
from ...base import BaseDecoder

# Note: PyCryptodome doesn't have Twofish, so we'll use a placeholder
# In production, you might need to use pycryptodomex or another library


class TwofishDecoder(BaseDecoder):
    """Decodes Twofish cipher."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode Twofish cipher.
        
        Note: PyCryptodome doesn't include Twofish. This is a stub implementation.
        For full support, consider using pycryptodomex or another library.
        
        Params:
            key: Encryption key (16, 24, or 32 bytes, hex string or base64)
            mode: 'ecb' or 'cbc' (default: 'cbc')
            iv: Initialization vector for CBC mode (16 bytes, hex string or base64)
        """
        try:
            return {"status": "error", "message": "Twofish not fully supported in PyCryptodome. Consider using pycryptodomex."}
        except Exception as e:
            return {"status": "error", "message": f"Twofish decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be Twofish encrypted."""
        try:
            data = self._parse_bytes(payload)
            if len(data) % 16 == 0 and len(data) >= 16:
                return "twofish"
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

