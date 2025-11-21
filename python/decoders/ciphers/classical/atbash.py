"""Atbash cipher decoder."""

from typing import Dict, Any
from ..base import BaseDecoder


class AtbashDecoder(BaseDecoder):
    """Decodes Atbash cipher (reverse alphabet substitution)."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Decode Atbash cipher (no parameters needed)."""
        try:
            result = self._atbash_decrypt(payload)
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be Atbash cipher."""
        if len(payload) < 10:
            return ""
        
        alpha_count = sum(1 for c in payload if c.isalpha())
        if alpha_count / len(payload) < 0.7:
            return ""
        
        return "atbash"
    
    def _atbash_decrypt(self, text: str) -> str:
        """Decrypt Atbash cipher (same as encryption - self-inverse)."""
        result = []
        for char in text:
            if char.isupper():
                # A(0) -> Z(25), B(1) -> Y(24), etc.
                result.append(chr(ord('Z') - (ord(char) - ord('A'))))
            elif char.islower():
                result.append(chr(ord('z') - (ord(char) - ord('a'))))
            else:
                result.append(char)
        return ''.join(result)

