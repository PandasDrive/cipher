"""Affine cipher decoder."""

from typing import Dict, Any
from ..base import BaseDecoder


class AffineDecoder(BaseDecoder):
    """Decodes Affine cipher: E(x) = (ax + b) mod 26."""
    
    # Valid 'a' values (must be coprime with 26)
    VALID_A = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode Affine cipher.
        
        Params:
            a: Multiplier (must be coprime with 26)
            b: Shift value
        """
        try:
            if 'a' in params and 'b' in params:
                a = int(params['a'])
                b = int(params['b'])
                
                if a not in self.VALID_A:
                    return {"status": "error", "message": f"Parameter 'a' must be one of {self.VALID_A}"}
                
                result = self._affine_decrypt(payload, a, b)
                return {"status": "success", "result": result}
            else:
                # Try all valid combinations
                best_result = None
                best_score = -1
                
                for a in self.VALID_A:
                    for b in range(26):
                        decoded = self._affine_decrypt(payload, a, b)
                        score = self._english_score(decoded)
                        if score > best_score:
                            best_score = score
                            best_result = decoded
                
                return {"status": "success", "result": best_result}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be Affine cipher."""
        if len(payload) < 10:
            return ""
        
        alpha_count = sum(1 for c in payload if c.isalpha())
        if alpha_count / len(payload) < 0.7:
            return ""
        
        return "affine"
    
    def _affine_decrypt(self, text: str, a: int, b: int) -> str:
        """Decrypt using Affine cipher."""
        # Find modular inverse of a mod 26
        a_inv = self._mod_inverse(a, 26)
        
        result = []
        for char in text:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                x = ord(char) - base
                # Decrypt: D(x) = a_inv * (x - b) mod 26
                decrypted = (a_inv * (x - b)) % 26
                result.append(chr(base + decrypted))
            else:
                result.append(char)
        
        return ''.join(result)
    
    def _mod_inverse(self, a: int, m: int) -> int:
        """Calculate modular inverse of a mod m."""
        for i in range(1, m):
            if (a * i) % m == 1:
                return i
        return 1
    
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

