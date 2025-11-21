package com.agency.omega;

import java.util.HashMap;
import java.util.Map;

/**
 * Example usage of CryptoBridge.
 * Demonstrates how to use the Java bridge to communicate with the Python daemon.
 */
public class OmegaExample {
    
    public static void main(String[] args) {
        CryptoBridge bridge = new CryptoBridge();
        
        try {
            System.out.println("Starting Project OMEGA...");
            bridge.start();
            
            if (!bridge.isRunning()) {
                System.err.println("Failed to start daemon!");
                return;
            }
            
            System.out.println("Daemon started successfully!\n");
            
            // Example 1: Decode Caesar cipher
            System.out.println("Example 1: Caesar Cipher");
            System.out.println("Input: KHOOR ZRUOG");
            Map<String, Object> params = new HashMap<>();
            params.put("shift", 3);
            String result = bridge.decode("cipher", "caesar", "KHOOR ZRUOG", params);
            System.out.println("Result: " + result);
            System.out.println();
            
            // Example 2: Decode Base64
            System.out.println("Example 2: Base64 Decoder");
            System.out.println("Input: SGVsbG8gV29ybGQh");
            result = bridge.decode("cipher", "base64", "SGVsbG8gV29ybGQh", new HashMap<>());
            System.out.println("Result: " + result);
            System.out.println();
            
            // Example 3: Decode Hex
            System.out.println("Example 3: Hex Decoder");
            System.out.println("Input: 48656c6c6f20576f726c64");
            result = bridge.decode("cipher", "hex", "48656c6c6f20576f726c64", new HashMap<>());
            System.out.println("Result: " + result);
            System.out.println();
            
            // Example 4: Decode Morse Code
            System.out.println("Example 4: Morse Code");
            System.out.println("Input: .... . .-.. .-.. --- / .-- --- .-. .-.. -..");
            result = bridge.decode("cipher", "morse", ".... . .-.. .-.. --- / .-- --- .-. .-.. -..", new HashMap<>());
            System.out.println("Result: " + result);
            System.out.println();
            
            // Example 5: Decode Vigenère cipher
            System.out.println("Example 5: Vigenère Cipher");
            System.out.println("Input: LXFOPVEFRNHR (key: LEMON)");
            params = new HashMap<>();
            params.put("key", "LEMON");
            result = bridge.decode("cipher", "vigenere", "LXFOPVEFRNHR", params);
            System.out.println("Result: " + result);
            System.out.println();
            
            // Example 6: Decode Atbash cipher
            System.out.println("Example 6: Atbash Cipher");
            System.out.println("Input: GSV XLFIRM");
            result = bridge.decode("cipher", "atbash", "GSV XLFIRM", new HashMap<>());
            System.out.println("Result: " + result);
            System.out.println();
            
        } catch (Exception e) {
            System.err.println("Error: " + e.getMessage());
            e.printStackTrace();
        } finally {
            System.out.println("Stopping daemon...");
            bridge.stop();
            System.out.println("Done!");
        }
    }
}

