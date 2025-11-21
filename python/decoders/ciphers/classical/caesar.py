"""Caesar cipher decoder."""

from typing import Dict, Any
from ..base import BaseDecoder


class CaesarDecoder(BaseDecoder):
    """Decodes Caesar cipher (shift cipher)."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode Caesar cipher.
        
        Params:
            shift: Integer shift value (default: 3, or tries all 0-25 if not provided)
        """
        try:
            if 'shift' in params:
                shift = int(params['shift'])
                result = self._caesar_shift(payload, -shift)
                return {"status": "success", "result": result}
            else:
                # Try all shifts and return the one with best English frequency
                best_result = None
                best_score = -1
                
                for shift in range(26):
                    decoded = self._caesar_shift(payload, -shift)
                    score = self._english_score(decoded)
                    if score > best_score:
                        best_score = score
                        best_result = decoded
                
                return {"status": "success", "result": best_result}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be Caesar cipher."""
        if len(payload) < 10:
            return ""
        
        # Check if mostly alphabetic
        alpha_count = sum(1 for c in payload if c.isalpha())
        if alpha_count / len(payload) < 0.7:
            return ""
        
        return "caesar"
    
    def _caesar_shift(self, text: str, shift: int) -> str:
        """Apply Caesar shift to text."""
        result = []
        for char in text:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                shifted = (ord(char) - base + shift) % 26
                result.append(chr(base + shifted))
            else:
                result.append(char)
        return ''.join(result)
    
    def _english_score(self, text: str) -> float:
        """Score text based on English letter frequency."""
        freq = {
            'e': 12.7, 't': 9.1, 'a': 8.2, 'o': 7.5, 'i': 7.0,
            'n': 6.7, 's': 6.3, 'h': 6.1, 'r': 6.0, 'd': 4.3,
            'l': 4.0, 'c': 2.8, 'u': 2.8, 'm': 2.4, 'w': 2.4,
            'f': 2.2, 'g': 2.0, 'y': 2.0, 'p': 1.9, 'b': 1.5,
            'v': 1.0, 'k': 0.8, 'j': 0.15, 'x': 0.15, 'q': 0.10, 'z': 0.07
        }
        
        text_lower = text.lower()
        score = 0.0
        total = 0
        
        for char in text_lower:
            if char.isalpha():
                score += freq.get(char, 0)
                total += 1
        
        return score / total if total > 0 else 0

