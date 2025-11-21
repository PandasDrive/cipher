"""AES cipher decoder using PyCryptodome."""

from typing import Dict, Any
import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
from ...base import BaseDecoder


class AESDecoder(BaseDecoder):
    """Decodes AES cipher (ECB, CBC, GCM modes)."""
    
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode AES cipher.
        
        Params:
            key: Encryption key (hex string or base64)
            mode: 'ecb', 'cbc', or 'gcm' (default: 'cbc')
            iv: Initialization vector for CBC/GCM (hex string or base64)
            nonce: Nonce for GCM mode (hex string or base64)
            tag: Authentication tag for GCM mode (hex string or base64)
        """
        try:
            # Get key
            if 'key' not in params:
                return {"status": "error", "message": "Key parameter required for AES"}
            
            key = self._parse_bytes(params['key'])
            mode = params.get('mode', 'cbc').lower()
            
            # Parse payload
            ciphertext = self._parse_bytes(payload)
            
            if mode == 'ecb':
                return self._decrypt_ecb(ciphertext, key)
            elif mode == 'cbc':
                if 'iv' not in params:
                    return {"status": "error", "message": "IV parameter required for AES-CBC"}
                iv = self._parse_bytes(params['iv'])
                return self._decrypt_cbc(ciphertext, key, iv)
            elif mode == 'gcm':
                if 'nonce' not in params:
                    return {"status": "error", "message": "Nonce parameter required for AES-GCM"}
                if 'tag' not in params:
                    return {"status": "error", "message": "Tag parameter required for AES-GCM"}
                nonce = self._parse_bytes(params['nonce'])
                tag = self._parse_bytes(params['tag'])
                return self._decrypt_gcm(ciphertext, key, nonce, tag)
            else:
                return {"status": "error", "message": f"Unsupported AES mode: {mode}"}
        except Exception as e:
            return {"status": "error", "message": f"AES decode failed: {str(e)}"}
    
    def identify(self, payload: str) -> str:
        """Identify if payload might be AES encrypted."""
        # AES produces ciphertext that's a multiple of block size (16 bytes)
        try:
            data = self._parse_bytes(payload)
            if len(data) % 16 == 0 and len(data) >= 16:
                return "aes"
        except:
            pass
        return ""
    
    def _decrypt_ecb(self, ciphertext: bytes, key: bytes) -> Dict[str, Any]:
        """Decrypt AES-ECB."""
        cipher = AES.new(key, AES.MODE_ECB)
        plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)
        result = plaintext.decode('utf-8', errors='replace')
        return {"status": "success", "result": result}
    
    def _decrypt_cbc(self, ciphertext: bytes, key: bytes, iv: bytes) -> Dict[str, Any]:
        """Decrypt AES-CBC."""
        cipher = AES.new(key, AES.MODE_CBC, iv)
        plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)
        result = plaintext.decode('utf-8', errors='replace')
        return {"status": "success", "result": result}
    
    def _decrypt_gcm(self, ciphertext: bytes, key: bytes, nonce: bytes, tag: bytes) -> Dict[str, Any]:
        """Decrypt AES-GCM."""
        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
        plaintext = cipher.decrypt_and_verify(ciphertext, tag)
        result = plaintext.decode('utf-8', errors='replace')
        return {"status": "success", "result": result}
    
    def _parse_bytes(self, data: str) -> bytes:
        """Parse hex string or base64 string to bytes."""
        data = data.strip()
        # Try hex first
        try:
            if len(data) % 2 == 0:
                return bytes.fromhex(data)
        except:
            pass
        # Try base64
        try:
            return base64.b64decode(data)
        except:
            pass
        # Try raw bytes
        return data.encode('utf-8')

