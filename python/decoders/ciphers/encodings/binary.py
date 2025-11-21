"""Binary encoding decoder."""

from typing import Dict, Any
from ...base import BaseDecoder


class BinaryDecoder(BaseDecoder):
    """Decodes binary encoding."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Decode binary encoding."""
        try:
            # Remove common separators
            clean_payload = payload.replace(' ', '').replace('-', '')
            
            # Convert binary string to bytes
            decoded_bytes = bytes(int(clean_payload[i:i+8], 2) 
                                 for i in range(0, len(clean_payload), 8))
            result = decoded_bytes.decode('utf-8', errors='replace')
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": f"Binary decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload is binary."""
        if len(payload) < 8:
            return ""
        
        clean_payload = payload.replace(' ', '').replace('-', '')
        if all(c in '01' for c in clean_payload) and len(clean_payload) % 8 == 0:
            return "binary"
        return ""

