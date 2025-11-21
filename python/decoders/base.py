"""Abstract base class for all decoders in Project OMEGA."""

from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseDecoder(ABC):
    """Abstract base class defining the interface for all decoders."""
    
    @abstractmethod
    def decode(self, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decode the given payload using the specified parameters.
        
        Args:
            payload: The encoded/encrypted string to decode
            params: Dictionary of algorithm-specific parameters (key, shift, mode, etc.)
            
        Returns:
            Dictionary with status and result:
            - {"status": "success", "result": "decoded_string"} on success
            - {"status": "error", "message": "error_description"} on failure
        """
        pass
    
    @abstractmethod
    def identify(self, payload: str) -> str:
        """
        Attempt to identify the cipher/encoding type from the payload.
        
        Args:
            payload: The encoded/encrypted string to analyze
            
        Returns:
            String identifier of the most likely cipher/encoding type,
            or empty string if identification is not possible
        """
        pass

