"""Vigenère cipher decoder."""

from typing import Dict, Any
from ..base import BaseDecoder


class VigenereDecoder(BaseDecoder):
    """Decodes Vigenère cipher (polyalphabetic substitution)."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode Vigenère cipher.
        
        Params:
            key: String key for decryption (required)
        """
        try:
            if 'key' not in params:
                return {"status": "error", "message": "Key parameter required for Vigenère cipher"}
            
            key = str(params['key']).upper()
            if not key.isalpha():
                return {"status": "error", "message": "Key must contain only alphabetic characters"}
            
            result = self._vigenere_decrypt(payload, key)
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be Vigenère cipher."""
        if len(payload) < 20:
            return ""
        
        alpha_count = sum(1 for c in payload if c.isalpha())
        if alpha_count / len(payload) < 0.7:
            return ""
        
        return "vigenere"
    
    def _vigenere_decrypt(self, text: str, key: str) -> str:
        """Decrypt text using Vigenère cipher."""
        result = []
        key_index = 0
        
        for char in text:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                key_char = key[key_index % len(key)]
                key_shift = ord(key_char.upper()) - ord('A')
                
                char_shifted = (ord(char) - base - key_shift) % 26
                result.append(chr(base + char_shifted))
                
                key_index += 1
            else:
                result.append(char)
        
        return ''.join(result)

