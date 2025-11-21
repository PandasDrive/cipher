"""Numpy-optimized XOR cipher solver."""

from typing import Dict, Any, List, Tuple
import numpy as np
from ..base import BaseDecoder


class XORSolver(BaseDecoder):
    """Brute force XOR cipher solver using numpy optimization."""
    
    # English letter frequency for scoring
    ENGLISH_FREQ = np.array([
        8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015, 6.094, 6.966, 0.153,
        0.772, 4.025, 2.406, 6.749, 7.507, 1.929, 0.095, 5.987, 6.327, 9.056,
        2.758, 0.978, 2.360, 0.150, 1.974, 0.074
    ]) / 100.0
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode XOR cipher by brute force.
        
        Params:
            key_length: Specific key length to try (optional, tries 1-256 if not provided)
            max_results: Maximum number of results to return (default: 5)
        """
        try:
            # Parse payload as hex or base64
            try:
                ciphertext = bytes.fromhex(payload)
            except:
                import base64
                ciphertext = base64.b64decode(payload)
            
            ciphertext_array = np.frombuffer(ciphertext, dtype=np.uint8)
            
            key_lengths = []
            if 'key_length' in params:
                key_lengths = [int(params['key_length'])]
            else:
                key_lengths = list(range(1, min(257, len(ciphertext) + 1)))
            
            max_results = int(params.get('max_results', 5))
            
            candidates = []
            
            for key_len in key_lengths:
                if key_len > len(ciphertext):
                    continue
                
                # Try all possible keys of this length
                # For efficiency, we'll try a subset of keys based on printable ASCII
                if key_len == 1:
                    # Try all 256 possible single-byte keys
                    keys_to_try = range(256)
                elif key_len <= 4:
                    # For short keys, try all combinations (limited)
                    keys_to_try = self._generate_key_candidates(key_len, limit=1000)
                else:
                    # For longer keys, use frequency analysis to guess key bytes
                    keys_to_try = self._smart_key_guess(ciphertext_array, key_len)
                
                for key_bytes in keys_to_try:
                    if isinstance(key_bytes, int):
                        key = np.array([key_bytes], dtype=np.uint8)
                    else:
                        key = np.array(key_bytes, dtype=np.uint8)
                    
                    # XOR decrypt using numpy
                    decrypted = self._xor_decrypt(ciphertext_array, key)
                    
                    # Score the result
                    score = self._score_text(decrypted)
                    
                    # Try to decode as UTF-8
                    try:
                        text = bytes(decrypted).decode('utf-8', errors='strict')
                        candidates.append((score, text, key.tobytes().hex()))
                    except:
                        # Not valid UTF-8, but might still be interesting
                        try:
                            text = bytes(decrypted).decode('latin-1', errors='replace')
                            # Lower score for non-UTF-8
                            candidates.append((score * 0.5, text, key.tobytes().hex()))
                        except:
                            pass
            
            # Sort by score and return top results
            candidates.sort(reverse=True, key=lambda x: x[0])
            top_candidates = candidates[:max_results]
            
            if not top_candidates:
                return {"status": "error", "message": "No valid decryptions found"}
            
            # Return best result
            best_score, best_text, best_key = top_candidates[0]
            
            result = {
                "status": "success",
                "result": best_text,
                "key": best_key,
                "score": float(best_score),
                "candidates": [
                    {"text": text, "key": key, "score": float(score)}
                    for score, text, key in top_candidates
                ]
            }
            
            return result
        except Exception as e:
            return {"status": "error", "message": f"XOR solve failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be XOR encrypted."""
        try:
            bytes.fromhex(payload)
            return "xor"
        except:
            try:
                import base64
                base64.b64decode(payload)
                return "xor"
            except:
                pass
        return ""
    
    def _xor_decrypt(self, ciphertext: np.ndarray, key: np.ndarray) -> np.ndarray:
        """XOR decrypt using numpy vectorized operations."""
        # Repeat key to match ciphertext length
        key_repeated = np.tile(key, (len(ciphertext) // len(key) + 1))[:len(ciphertext)]
        # XOR operation
        return np.bitwise_xor(ciphertext, key_repeated)
    
    def _score_text(self, text_bytes: np.ndarray) -> float:
        """Score text based on English letter frequency."""
        # Convert to lowercase and count letters
        text_lower = np.char.lower(text_bytes.astype('U1'))
        
        # Count letter frequencies
        letter_counts = np.zeros(26)
        total_letters = 0
        
        for byte_val in text_bytes:
            if 65 <= byte_val <= 90:  # A-Z
                letter_counts[byte_val - 65] += 1
                total_letters += 1
            elif 97 <= byte_val <= 122:  # a-z
                letter_counts[byte_val - 97] += 1
                total_letters += 1
        
        if total_letters == 0:
            return 0.0
        
        # Calculate frequency distribution
        freq = letter_counts / total_letters
        
        # Calculate correlation with English frequencies
        # Use cosine similarity or dot product
        score = np.dot(freq, self.ENGLISH_FREQ)
        
        # Bonus for printable ASCII
        printable_count = np.sum((text_bytes >= 32) & (text_bytes <= 126))
        printable_ratio = printable_count / len(text_bytes) if len(text_bytes) > 0 else 0
        
        # Combined score
        return score * 0.7 + printable_ratio * 0.3
    
    def _generate_key_candidates(self, key_len: int, limit: int = 1000) -> List[bytes]:
        """Generate key candidates for brute force."""
        candidates = []
        
        # Try common patterns
        # Single byte keys
        if key_len == 1:
            return [bytes([i]) for i in range(256)]
        
        # Try printable ASCII keys
        printable = list(range(32, 127))
        
        # Limit combinations for longer keys
        if key_len <= 2:
            for b1 in printable[:min(100, len(printable))]:
                if key_len == 1:
                    candidates.append(bytes([b1]))
                else:
                    for b2 in printable[:min(100, len(printable))]:
                        candidates.append(bytes([b1, b2]))
                        if len(candidates) >= limit:
                            return candidates
        
        # For longer keys, return empty and use smart guessing
        return []
    
    def _smart_key_guess(self, ciphertext: np.ndarray, key_len: int) -> List[bytes]:
        """Use frequency analysis to guess key bytes."""
        candidates = []
        
        # For each key position, find the byte that produces best English frequency
        key_bytes = []
        
        for i in range(key_len):
            # Extract bytes at this key position
            positions = np.arange(i, len(ciphertext), key_len)
            cipher_bytes = ciphertext[positions]
            
            # Try all possible key bytes for this position
            best_byte = 0
            best_score = -1
            
            for key_byte in range(256):
                decrypted = np.bitwise_xor(cipher_bytes, key_byte)
                
                # Score this decryption
                letter_counts = np.zeros(26)
                total_letters = 0
                
                for byte_val in decrypted:
                    if 65 <= byte_val <= 90:
                        letter_counts[byte_val - 65] += 1
                        total_letters += 1
                    elif 97 <= byte_val <= 122:
                        letter_counts[byte_val - 97] += 1
                        total_letters += 1
                
                if total_letters > 0:
                    freq = letter_counts / total_letters
                    score = np.dot(freq, self.ENGLISH_FREQ)
                    
                    if score > best_score:
                        best_score = score
                        best_byte = key_byte
            
            key_bytes.append(best_byte)
        
        candidates.append(bytes(key_bytes))
        
        # Also try variations (neighboring bytes)
        for i in range(len(key_bytes)):
            for offset in [-1, 1]:
                variant = list(key_bytes)
                variant[i] = (variant[i] + offset) % 256
                candidates.append(bytes(variant))
        
        return candidates

