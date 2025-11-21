"""Auto-detection of cipher types using entropy and frequency analysis."""

from typing import Dict, List, Tuple
import numpy as np
from scipy.stats import entropy
from collections import Counter
import base64
import binascii
import re


class CipherAutoDetector:
    """Automatically identifies cipher/encoding types from payload."""
    
    # English letter frequency distribution
    ENGLISH_FREQ = {
        'e': 12.702, 't': 9.056, 'a': 8.167, 'o': 7.507, 'i': 6.966,
        'n': 6.749, 's': 6.327, 'h': 6.094, 'r': 5.987, 'd': 4.253,
        'l': 4.025, 'c': 2.782, 'u': 2.758, 'm': 2.406, 'w': 2.360,
        'f': 2.228, 'g': 2.015, 'y': 1.974, 'p': 1.929, 'b': 1.492,
        'v': 0.978, 'k': 0.772, 'j': 0.153, 'x': 0.150, 'q': 0.095,
        'z': 0.074
    }
    
    def identify_cipher(self, payload: str) -> List[Tuple[str, float]]:
        """
        Identify the most likely cipher/encoding type.
        
        Returns:
            List of (cipher_type, probability_score) tuples, sorted by score
        """
        scores = {}
        
        # Check encodings first (they have distinct patterns)
        scores.update(self._check_encodings(payload))
        
        # Check classical ciphers
        scores.update(self._check_classical_ciphers(payload))
        
        # Check modern ciphers
        scores.update(self._check_modern_ciphers(payload))
        
        # Sort by score
        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return sorted_scores
    
    def _check_encodings(self, payload: str) -> Dict[str, float]:
        """Check for encoding types."""
        scores = {}
        
        # Base64
        if self._is_base64(payload):
            scores['base64'] = 0.95
        
        # Base32
        if self._is_base32(payload):
            scores['base32'] = 0.95
        
        # ASCII85
        if self._is_ascii85(payload):
            scores['ascii85'] = 0.95
        
        # Hex
        if self._is_hex(payload):
            scores['hex'] = 0.90
        
        # Binary
        if self._is_binary(payload):
            scores['binary'] = 0.90
        
        # Morse code
        if self._is_morse(payload):
            scores['morse'] = 0.95
        
        return scores
    
    def _check_classical_ciphers(self, payload: str) -> Dict[str, float]:
        """Check for classical cipher types."""
        scores = {}
        
        # Clean payload for analysis
        alpha_only = re.sub(r'[^A-Za-z]', '', payload)
        if len(alpha_only) < 10:
            return scores
        
        alpha_ratio = len(alpha_only) / len(payload) if len(payload) > 0 else 0
        
        if alpha_ratio < 0.7:
            return scores  # Not likely a classical cipher
        
        # Calculate entropy
        text_entropy = self._calculate_entropy(payload)
        
        # Calculate letter frequency correlation with English
        freq_score = self._frequency_analysis(alpha_only)
        
        # Atbash (self-inverse, same characteristics as plaintext)
        if 0.6 < freq_score < 0.8:
            scores['atbash'] = 0.6
        
        # Caesar cipher (shifted but maintains frequency distribution)
        if freq_score > 0.5:
            scores['caesar'] = 0.7 * freq_score
        
        # Vigenère (polyalphabetic, flattens frequency distribution)
        if text_entropy > 3.5 and freq_score < 0.4:
            scores['vigenere'] = 0.6
        
        # Affine (similar to Caesar but different mapping)
        if freq_score > 0.4:
            scores['affine'] = 0.5 * freq_score
        
        # Rail Fence (transposition, maintains letter frequencies)
        if freq_score > 0.6 and text_entropy < 4.0:
            scores['rail_fence'] = 0.5
        
        # Playfair (digraph substitution, even length)
        if len(alpha_only) % 2 == 0 and freq_score > 0.4:
            scores['playfair'] = 0.4
        
        return scores
    
    def _check_modern_ciphers(self, payload: str) -> Dict[str, float]:
        """Check for modern cipher types."""
        scores = {}
        
        try:
            # Try to parse as bytes
            try:
                data = bytes.fromhex(payload)
            except:
                try:
                    data = base64.b64decode(payload)
                except:
                    return scores
            
            if len(data) == 0:
                return scores
            
            # Calculate byte entropy
            byte_entropy = self._calculate_byte_entropy(data)
            
            # High entropy suggests encryption
            if byte_entropy > 7.5:
                # Check block sizes
                if len(data) % 16 == 0:
                    scores['aes'] = 0.7
                elif len(data) % 8 == 0:
                    scores['des'] = 0.6
                    scores['blowfish'] = 0.5
                    scores['cast128'] = 0.4
                
                # Stream ciphers (any length)
                scores['rc4'] = 0.5
                scores['chacha20'] = 0.4
                scores['xor'] = 0.6
            
            # XOR often has medium entropy
            elif 6.0 < byte_entropy < 7.5:
                scores['xor'] = 0.7
            
        except:
            pass
        
        return scores
    
    def _is_base64(self, payload: str) -> bool:
        """Check if payload is Base64."""
        if len(payload) < 4 or len(payload) % 4 != 0:
            return False
        valid_chars = set('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=')
        return all(c in valid_chars for c in payload)
    
    def _is_base32(self, payload: str) -> bool:
        """Check if payload is Base32."""
        if len(payload) < 4:
            return False
        valid_chars = set('ABCDEFGHIJKLMNOPQRSTUVWXYZ234567=')
        return all(c in valid_chars for c in payload.upper())
    
    def _is_ascii85(self, payload: str) -> bool:
        """Check if payload is ASCII85."""
        if len(payload) < 4:
            return False
        # ASCII85 uses characters from ! (33) to u (117)
        clean = payload.replace(' ', '').replace('\t', '').replace('\n', '').replace('\r', '')
        return all(33 <= ord(c) <= 117 for c in clean)
    
    def _is_hex(self, payload: str) -> bool:
        """Check if payload is hexadecimal."""
        if len(payload) < 2:
            return False
        clean = payload.replace(' ', '').replace('-', '').replace(':', '')
        return all(c in '0123456789ABCDEFabcdef' for c in clean) and len(clean) % 2 == 0
    
    def _is_binary(self, payload: str) -> bool:
        """Check if payload is binary."""
        if len(payload) < 8:
            return False
        clean = payload.replace(' ', '').replace('-', '')
        return all(c in '01' for c in clean) and len(clean) % 8 == 0
    
    def _is_morse(self, payload: str) -> bool:
        """Check if payload is Morse code."""
        if len(payload) < 2:
            return False
        valid_chars = set('.- /')
        return all(c in valid_chars or c.isspace() for c in payload)
    
    def _calculate_entropy(self, text: str) -> float:
        """Calculate Shannon entropy of text."""
        if not text:
            return 0.0
        
        # Count character frequencies
        counter = Counter(text)
        total = len(text)
        
        # Calculate probabilities
        probs = [count / total for count in counter.values()]
        
        # Calculate entropy
        return entropy(probs, base=2)
    
    def _calculate_byte_entropy(self, data: bytes) -> float:
        """Calculate Shannon entropy of byte data."""
        if not data:
            return 0.0
        
        # Count byte frequencies
        counter = Counter(data)
        total = len(data)
        
        # Calculate probabilities
        probs = [count / total for count in counter.values()]
        
        # Calculate entropy (max is 8.0 for random bytes)
        return entropy(probs, base=2)
    
    def _frequency_analysis(self, text: str) -> float:
        """Calculate correlation with English letter frequency."""
        if not text:
            return 0.0
        
        text_lower = text.lower()
        counter = Counter(text_lower)
        total_letters = sum(count for char, count in counter.items() if char.isalpha())
        
        if total_letters == 0:
            return 0.0
        
        # Calculate observed frequencies
        observed_freq = {}
        for char in 'abcdefghijklmnopqrstuvwxyz':
            count = counter.get(char, 0)
            observed_freq[char] = (count / total_letters) * 100.0
        
        # Calculate correlation with English frequencies
        correlation = 0.0
        for char in 'abcdefghijklmnopqrstuvwxyz':
            expected = self.ENGLISH_FREQ.get(char, 0)
            observed = observed_freq.get(char, 0)
            # Use cosine similarity or simple correlation
            correlation += min(expected, observed) / max(expected, 1.0)
        
        return correlation / 26.0

