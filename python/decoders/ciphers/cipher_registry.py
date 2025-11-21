"""Registry for mapping cipher algorithm names to decoder classes."""

from typing import Dict, Type, Optional
from ..base import BaseDecoder

# Classical ciphers
from .classical.caesar import CaesarDecoder
from .classical.vigenere import VigenereDecoder
from .classical.affine import AffineDecoder
from .classical.rail_fence import RailFenceDecoder
from .classical.playfair import PlayfairDecoder
from .classical.atbash import AtbashDecoder

# Modern ciphers
from .modern.aes import AESDecoder
from .modern.des import DESDecoder
from .modern.triple_des import TripleDESDecoder
from .modern.blowfish import BlowfishDecoder
from .modern.twofish import TwofishDecoder
from .modern.cast128 import CAST128Decoder
from .modern.rc4 import RC4Decoder
from .modern.chacha20 import ChaCha20Decoder

# Encodings
from .encodings.base64 import Base64Decoder
from .encodings.base32 import Base32Decoder
from .encodings.ascii85 import Ascii85Decoder
from .encodings.hex import HexDecoder
from .encodings.binary import BinaryDecoder
from .encodings.morse import MorseDecoder

# XOR solver
from .xor_solver import XORSolver


class CipherRegistry:
    """Registry for cipher decoder classes."""
    
    def __init__(self):
        """Initialize the registry with all cipher decoders."""
        self._decoders: Dict[str, Type[BaseDecoder]] = {}
        self._register_all()
    
    def _register_all(self):
        """Register all cipher decoders."""
        # Classical ciphers
        self._decoders['caesar'] = CaesarDecoder
        self._decoders['vigenere'] = VigenereDecoder
        self._decoders['affine'] = AffineDecoder
        self._decoders['rail_fence'] = RailFenceDecoder
        self._decoders['playfair'] = PlayfairDecoder
        self._decoders['atbash'] = AtbashDecoder
        
        # Modern ciphers
        self._decoders['aes'] = AESDecoder
        self._decoders['des'] = DESDecoder
        self._decoders['triple_des'] = TripleDESDecoder
        self._decoders['3des'] = TripleDESDecoder  # Alias
        self._decoders['blowfish'] = BlowfishDecoder
        self._decoders['twofish'] = TwofishDecoder
        self._decoders['cast128'] = CAST128Decoder
        self._decoders['cast'] = CAST128Decoder  # Alias
        self._decoders['rc4'] = RC4Decoder
        self._decoders['chacha20'] = ChaCha20Decoder
        
        # Encodings
        self._decoders['base64'] = Base64Decoder
        self._decoders['base32'] = Base32Decoder
        self._decoders['ascii85'] = Ascii85Decoder
        self._decoders['hex'] = HexDecoder
        self._decoders['binary'] = BinaryDecoder
        self._decoders['morse'] = MorseDecoder
        
        # XOR solver
        self._decoders['xor'] = XORSolver
    
    def get_decoder(self, algorithm: str) -> Optional[BaseDecoder]:
        """
        Get a decoder instance for the given algorithm.
        
        Args:
            algorithm: Algorithm name (case-insensitive)
            
        Returns:
            Decoder instance or None if not found
        """
        algorithm_lower = algorithm.lower().replace('-', '_').replace(' ', '_')
        
        decoder_class = self._decoders.get(algorithm_lower)
        if decoder_class:
            return decoder_class()
        
        return None
    
    def list_algorithms(self) -> list:
        """List all registered algorithm names."""
        return sorted(set(self._decoders.keys()))


# Global registry instance
_registry_instance: Optional[CipherRegistry] = None


def get_registry() -> CipherRegistry:
    """Get the global cipher registry instance."""
    global _registry_instance
    if _registry_instance is None:
        _registry_instance = CipherRegistry()
    return _registry_instance

