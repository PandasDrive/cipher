#!/usr/bin/env python3
"""
Project OMEGA Python Daemon
Persistent background service that decodes cipher/encoding/signal/ECC data.
Communicates via STDIN/STDOUT using JSON.
"""

import sys
import json
import traceback
from typing import Dict, Any

# Import decoders
from decoders.ciphers.cipher_registry import get_registry
from decoders.base import BaseDecoder

# Import signal and ECC decoders (stubs for Phase 2)
# These will be implemented in Phase 2
try:
    from decoders.signals import *  # noqa
    from decoders.ecc import *  # noqa
except ImportError:
    pass


class OmegaDaemon:
    """Main daemon class that handles requests and routes to decoders."""
    
    def __init__(self):
        """Initialize the daemon."""
        self.cipher_registry = get_registry()
        # Signal and ECC registries will be added in Phase 2
    
    def process_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a decode request.
        
        Args:
            request: JSON request dictionary with:
                - type: "cipher", "signal", or "ecc"
                - algorithm: Algorithm name
                - payload: Data to decode
                - params: Optional parameters dictionary
        
        Returns:
            JSON response dictionary with status and result
        """
        try:
            # Validate request
            if 'type' not in request:
                return {"status": "error", "message": "Missing 'type' field in request"}
            
            if 'algorithm' not in request:
                return {"status": "error", "message": "Missing 'algorithm' field in request"}
            
            if 'payload' not in request:
                return {"status": "error", "message": "Missing 'payload' field in request"}
            
            request_type = request['type'].lower()
            algorithm = request['algorithm']
            payload = request['payload']
            params = request.get('params', {})
            
            # Route to appropriate decoder
            if request_type == 'cipher':
                return self._process_cipher(algorithm, payload, params)
            elif request_type == 'signal':
                return self._process_signal(algorithm, payload, params)
            elif request_type == 'ecc':
                return self._process_ecc(algorithm, payload, params)
            else:
                return {"status": "error", "message": f"Unknown request type: {request_type}"}
        
        except Exception as e:
            return {"status": "error", "message": f"Request processing failed: {str(e)}"}
    
    def _process_cipher(self, algorithm: str, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Process cipher decode request."""
        try:
            decoder = self.cipher_registry.get_decoder(algorithm)
            if decoder is None:
                return {"status": "error", "message": f"Unknown cipher algorithm: {algorithm}"}
            
            result = decoder.decode(payload, params)
            return result
        
        except Exception as e:
            return {"status": "error", "message": f"Cipher decode failed: {str(e)}"}
    
    def _process_signal(self, algorithm: str, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Process signal processing request (Phase 2 - stub)."""
        return {
            "status": "not_implemented",
            "message": "Signal processing module coming in Phase 2"
        }
    
    def _process_ecc(self, algorithm: str, payload: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Process ECC decode request (Phase 2 - stub)."""
        return {
            "status": "not_implemented",
            "message": "ECC module coming in Phase 2"
        }
    
    def run(self):
        """Main daemon loop - reads from STDIN, processes, writes to STDOUT."""
        while True:
            try:
                # Read line from STDIN
                line = sys.stdin.readline()
                
                # Check for EOF (process termination)
                if not line:
                    break
                
                # Skip empty lines
                line = line.strip()
                if not line:
                    continue
                
                # Parse JSON request
                try:
                    request = json.loads(line)
                except json.JSONDecodeError as e:
                    response = {"status": "error", "message": f"Invalid JSON: {str(e)}"}
                    self._write_response(response)
                    continue
                
                # Process request
                response = self.process_request(request)
                
                # Write response
                self._write_response(response)
                
                # Flush stdout immediately (important for unbuffered I/O)
                sys.stdout.flush()
            
            except KeyboardInterrupt:
                # Graceful shutdown on Ctrl+C
                break
            except Exception as e:
                # Catch all other exceptions to keep daemon alive
                response = {
                    "status": "error",
                    "message": f"Unexpected error: {str(e)}",
                    "traceback": traceback.format_exc()
                }
                self._write_response(response)
                sys.stdout.flush()
    
    def _write_response(self, response: Dict[str, Any]):
        """Write JSON response to STDOUT."""
        try:
            json_str = json.dumps(response, ensure_ascii=False)
            print(json_str, flush=True)
        except Exception as e:
            # Fallback error response if JSON serialization fails
            error_response = {"status": "error", "message": f"Response serialization failed: {str(e)}"}
            print(json.dumps(error_response), flush=True)


def main():
    """Entry point for the daemon."""
    daemon = OmegaDaemon()
    daemon.run()


if __name__ == '__main__':
    main()

