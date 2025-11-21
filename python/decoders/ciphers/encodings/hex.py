"""Hexadecimal encoding decoder."""

from typing import Dict, Any
import binascii
from ...base import BaseDecoder


class HexDecoder(BaseDecoder):
    """Decodes hexadecimal encoding."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Decode hexadecimal encoding."""
        try:
            # Remove common separators
            clean_payload = payload.replace(' ', '').replace('-', '').replace(':', '')
            
            decoded_bytes = binascii.unhexlify(clean_payload)
            result = decoded_bytes.decode('utf-8', errors='replace')
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": f"Hex decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload is hexadecimal."""
        if len(payload) < 2:
            return ""
        
        # Hex uses 0-9, A-F, a-f, and common separators
        clean_payload = payload.replace(' ', '').replace('-', '').replace(':', '')
        if all(c in '0123456789ABCDEFabcdef' for c in clean_payload) and len(clean_payload) % 2 == 0:
            return "hex"
        return ""

