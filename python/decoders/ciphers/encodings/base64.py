"""Base64 encoding decoder."""

from typing import Dict, Any
import base64
from ...base import BaseDecoder


class Base64Decoder(BaseDecoder):
    """Decodes Base64 encoding."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Decode Base64 encoding."""
        try:
            # Try to decode
            decoded_bytes = base64.b64decode(payload, validate=True)
            result = decoded_bytes.decode('utf-8', errors='replace')
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": f"Base64 decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload is Base64."""
        if len(payload) < 4:
            return ""
        
        # Base64 uses A-Z, a-z, 0-9, +, /, and = for padding
        valid_chars = set('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=')
        if all(c in valid_chars for c in payload) and len(payload) % 4 == 0:
            return "base64"
        return ""

