"""Base32 encoding decoder."""

from typing import Dict, Any
import base64
from ...base import BaseDecoder


class Base32Decoder(BaseDecoder):
    """Decodes Base32 encoding."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Decode Base32 encoding."""
        try:
            # Add padding if needed
            payload = payload.upper()
            missing_padding = len(payload) % 8
            if missing_padding:
                payload += '=' * (8 - missing_padding)
            
            decoded_bytes = base64.b32decode(payload, casefold=True)
            result = decoded_bytes.decode('utf-8', errors='replace')
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": f"Base32 decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload is Base32."""
        if len(payload) < 4:
            return ""
        
        # Base32 uses A-Z, 2-7, and = for padding
        valid_chars = set('ABCDEFGHIJKLMNOPQRSTUVWXYZ234567=')
        if all(c in valid_chars for c in payload.upper()):
            return "base32"
        return ""

