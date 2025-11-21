"""Morse code decoder."""

from typing import Dict, Any
from ...base import BaseDecoder


class MorseDecoder(BaseDecoder):
    """Decodes Morse code."""
    
    MORSE_CODE = {
        '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
        '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
        '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
        '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
        '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
        '--..': 'Z',
        '-----': '0', '.----': '1', '..---': '2', '...--': '3', '....-': '4',
        '.....': '5', '-....': '6', '--...': '7', '---..': '8', '----.': '9',
        '.-.-.-': '.', '--..--': ',', '..--..': '?', '.----.': "'", '-.-.--': '!',
        '-..-.': '/', '-.--.': '(', '-.--.-': ')', '.-...': '&', '---...': ':',
        '-.-.-.': ';', '-...-': '=', '.-.-.': '+', '-....-': '-', '..--.-': '_',
        '.-..-.': '"', '...-..-': '$', '.--.-.': '@'
    }
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Decode Morse code."""
        try:
            # Handle different separators
            words = payload.replace('/', ' / ').split()
            result = []
            
            for word in words:
                if word == '/':
                    result.append(' ')
                elif word in self.MORSE_CODE:
                    result.append(self.MORSE_CODE[word])
                else:
                    # Try to decode character by character
                    chars = word.split()
                    for char in chars:
                        if char in self.MORSE_CODE:
                            result.append(self.MORSE_CODE[char])
                        else:
                            result.append('?')
            
            decoded = ''.join(result)
            return {"status": "success", "result": decoded}
        except Exception as e:
            return {"status": "error", "message": f"Morse decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload is Morse code."""
        if len(payload) < 2:
            return ""
        
        # Morse uses only dots, dashes, spaces, and slashes
        valid_chars = set('.- /')
        if all(c in valid_chars or c.isspace() for c in payload):
            return "morse"
        return ""

