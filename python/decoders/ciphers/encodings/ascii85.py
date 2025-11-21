"""ASCII85 encoding decoder."""

from typing import Dict, Any
import base64
from ...base import BaseDecoder


class Ascii85Decoder(BaseDecoder):
    """Decodes ASCII85 (Base85) encoding."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Decode ASCII85 encoding."""
        try:
            decoded_bytes = base64.a85decode(payload, adobe=False)
            result = decoded_bytes.decode('utf-8', errors='replace')
            return {"status": "success", "result": result}
        except Exception as e:
            # Try Adobe variant
            try:
                decoded_bytes = base64.a85decode(payload, adobe=True)
                result = decoded_bytes.decode('utf-8', errors='replace')
                return {"status": "success", "result": result}
            except:
                return {"status": "error", "message": f"ASCII85 decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload is ASCII85."""
        if len(payload) < 4:
            return ""
        
        # ASCII85 uses characters from ! to u (33-117)
        if all(33 <= ord(c) <= 117 for c in payload if c not in ' \t\n\r'):
            return "ascii85"
        return ""

