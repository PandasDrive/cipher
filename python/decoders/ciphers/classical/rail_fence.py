"""Rail Fence cipher decoder."""

from typing import Dict, Any
from ..base import BaseDecoder


class RailFenceDecoder(BaseDecoder):
    """Decodes Rail Fence cipher (zigzag transposition)."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode Rail Fence cipher.
        
        Params:
            rails: Number of rails (default: 3, or tries 2-10 if not provided)
        """
        try:
            if 'rails' in params:
                rails = int(params['rails'])
                if rails < 2:
                    return {"status": "error", "message": "Number of rails must be at least 2"}
                result = self._rail_fence_decrypt(payload, rails)
                return {"status": "success", "result": result}
            else:
                # Try different rail counts
                best_result = None
                best_score = -1
                
                for rails in range(2, min(11, len(payload) // 2 + 1)):
                    decoded = self._rail_fence_decrypt(payload, rails)
                    score = self._readability_score(decoded)
                    if score > best_score:
                        best_score = score
                        best_result = decoded
                
                return {"status": "success", "result": best_result if best_result else payload}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be Rail Fence cipher."""
        if len(payload) < 10:
            return ""
        
        return "rail_fence"
    
    def _rail_fence_decrypt(self, text: str, rails: int) -> str:
        """Decrypt Rail Fence cipher."""
        if rails == 1:
            return text
        
        # Create pattern matrix
        pattern = []
        for i in range(rails):
            pattern.append([])
        
        # Calculate positions
        direction = 1
        row = 0
        
        positions = []
        for i in range(len(text)):
            positions.append(row)
            row += direction
            if row == rails - 1 or row == 0:
                direction = -direction
        
        # Fill pattern with positions
        char_index = 0
        for row in range(rails):
            for col in range(len(text)):
                if positions[col] == row:
                    pattern[row].append(char_index)
                    char_index += 1
        
        # Read in zigzag order
        result = [''] * len(text)
        char_index = 0
        direction = 1
        row = 0
        
        for i in range(len(text)):
            if pattern[row]:
                pos = pattern[row].pop(0)
                result[pos] = text[char_index]
                char_index += 1
            
            row += direction
            if row == rails - 1 or row == 0:
                direction = -direction
        
        return ''.join(result)
    
    def _readability_score(self, text: str) -> float:
        """Score text based on common English words and patterns."""
        common_words = ['the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'her', 'was', 'one', 'our', 'out', 'day', 'get', 'has', 'him', 'his', 'how', 'man', 'new', 'now', 'old', 'see', 'two', 'way', 'who', 'boy', 'did', 'its', 'let', 'put', 'say', 'she', 'too', 'use']
        
        text_lower = text.lower()
        words = text_lower.split()
        matches = sum(1 for word in words if word in common_words)
        
        return matches / len(words) if words else 0

