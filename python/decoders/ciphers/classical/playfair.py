"""Playfair cipher decoder."""

from typing import Dict, Any, List
from ..base import BaseDecoder
import re


class PlayfairDecoder(BaseDecoder):
    """Decodes Playfair cipher (5x5 matrix digraph substitution)."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode Playfair cipher.
        
        Params:
            key: String key for generating the Playfair square (required)
        """
        try:
            if 'key' not in params:
                return {"status": "error", "message": "Key parameter required for Playfair cipher"}
            
            key = str(params['key']).upper().replace('J', 'I')
            if not key.isalpha():
                return {"status": "error", "message": "Key must contain only alphabetic characters"}
            
            matrix = self._generate_matrix(key)
            result = self._playfair_decrypt(payload, matrix)
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be Playfair cipher."""
        if len(payload) < 10:
            return ""
        
        # Playfair typically has even length (after padding)
        alpha_only = re.sub(r'[^A-Za-z]', '', payload)
        if len(alpha_only) % 2 != 0:
            return ""
        
        return "playfair"
    
    def _generate_matrix(self, key: str) -> List[List[str]]:
        """Generate 5x5 Playfair matrix from key."""
        # Remove duplicates while preserving order
        seen = set()
        key_chars = []
        for char in key:
            if char.isalpha() and char not in seen:
                key_chars.append(char)
                seen.add(char)
        
        # Add remaining alphabet (I and J are treated as same)
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        for char in alphabet:
            if char not in seen:
                key_chars.append(char)
        
        # Create 5x5 matrix
        matrix = []
        for i in range(5):
            row = []
            for j in range(5):
                row.append(key_chars[i * 5 + j])
            matrix.append(row)
        
        return matrix
    
    def _playfair_decrypt(self, text: str, matrix: List[List[str]]) -> str:
        """Decrypt Playfair cipher."""
        # Clean and prepare text
        text = re.sub(r'[^A-Za-z]', '', text.upper().replace('J', 'I'))
        
        # Ensure even length
        if len(text) % 2 != 0:
            text += 'X'
        
        result = []
        
        # Process digraphs
        for i in range(0, len(text), 2):
            char1 = text[i]
            char2 = text[i + 1]
            
            pos1 = self._find_position(char1, matrix)
            pos2 = self._find_position(char2, matrix)
            
            if pos1[0] == pos2[0]:
                # Same row: shift left
                new_col1 = (pos1[1] - 1) % 5
                new_col2 = (pos2[1] - 1) % 5
                result.append(matrix[pos1[0]][new_col1])
                result.append(matrix[pos2[0]][new_col2])
            elif pos1[1] == pos2[1]:
                # Same column: shift up
                new_row1 = (pos1[0] - 1) % 5
                new_row2 = (pos2[0] - 1) % 5
                result.append(matrix[new_row1][pos1[1]])
                result.append(matrix[new_row2][pos2[1]])
            else:
                # Rectangle: swap columns
                result.append(matrix[pos1[0]][pos2[1]])
                result.append(matrix[pos2[0]][pos1[1]])
        
        return ''.join(result)
    
    def _find_position(self, char: str, matrix: List[List[str]]) -> tuple:
        """Find position of character in matrix."""
        for i in range(5):
            for j in range(5):
                if matrix[i][j] == char:
                    return (i, j)
        return (0, 0)

