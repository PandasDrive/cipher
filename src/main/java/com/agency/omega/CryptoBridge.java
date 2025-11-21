package com.agency.omega;

import com.fasterxml.jackson.annotation.JsonProperty;
import com.fasterxml.jackson.databind.ObjectMapper;

import java.io.*;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.HashMap;
import java.util.Map;
import java.util.concurrent.*;
import java.util.concurrent.locks.ReentrantLock;

/**
 * CryptoBridge - Java Controller for Project OMEGA
 * 
 * Manages communication with the persistent Python daemon via STDIN/STDOUT JSON pipes.
 * Uses ProcessBuilder to spawn the Python process and maintains separate threads
 * for reading and writing.
 */
public class CryptoBridge {
    
    private Process pythonProcess;
    private BufferedWriter processInput;
    private BufferedReader processOutput;
    private final ObjectMapper objectMapper;
    private final ReentrantLock writeLock;
    private final ExecutorService executorService;
    private final Map<String, CompletableFuture<String>> pendingRequests;
    private volatile boolean isRunning;
    
    // Request/Response POJOs
    public static class DecodeRequest {
        @JsonProperty("type")
        public String type;
        
        @JsonProperty("algorithm")
        public String algorithm;
        
        @JsonProperty("payload")
        public String payload;
        
        @JsonProperty("params")
        public Map<String, Object> params;
        
        public DecodeRequest() {
            this.params = new HashMap<>();
        }
        
        public DecodeRequest(String type, String algorithm, String payload, Map<String, Object> params) {
            this.type = type;
            this.algorithm = algorithm;
            this.payload = payload;
            this.params = params != null ? params : new HashMap<>();
        }
    }
    
    public static class DecodeResponse {
        @JsonProperty("status")
        public String status;
        
        @JsonProperty("result")
        public String result;
        
        @JsonProperty("message")
        public String message;
        
        @JsonProperty("key")
        public String key;
        
        @JsonProperty("score")
        public Double score;
    }
    
    /**
     * Constructor - initializes the bridge but does not start the daemon.
     */
    public CryptoBridge() {
        this.objectMapper = new ObjectMapper();
        this.writeLock = new ReentrantLock();
        this.executorService = Executors.newCachedThreadPool();
        this.pendingRequests = new ConcurrentHashMap<>();
        this.isRunning = false;
    }
    
    /**
     * Start the Python daemon process.
     * 
     * @throws IOException if the process cannot be started
     */
    public void start() throws IOException {
        if (isRunning) {
            return;
        }
        
        // Get the path to the Python daemon script
        Path projectRoot = Paths.get(System.getProperty("user.dir"));
        Path daemonScript = projectRoot.resolve("python").resolve("omega_daemon.py");
        
        // Build the process command
        ProcessBuilder processBuilder = new ProcessBuilder(
            "python", "-u", daemonScript.toString()
        );
        
        // Set working directory
        processBuilder.directory(projectRoot.toFile());
        
        // Redirect error stream to stdout for debugging
        processBuilder.redirectErrorStream(true);
        
        // Start the process
        pythonProcess = processBuilder.start();
        
        // Get input/output streams
        processInput = new BufferedWriter(
            new OutputStreamWriter(pythonProcess.getOutputStream(), "UTF-8")
        );
        processOutput = new BufferedReader(
            new InputStreamReader(pythonProcess.getInputStream(), "UTF-8")
        );
        
        isRunning = true;
        
        // Start the reader thread
        executorService.submit(this::readLoop);
        
        // Monitor process health
        executorService.submit(this::monitorProcess);
    }
    
    /**
     * Stop the Python daemon process.
     */
    public void stop() {
        if (!isRunning) {
            return;
        }
        
        isRunning = false;
        
        try {
            if (processInput != null) {
                processInput.close();
            }
            if (processOutput != null) {
                processOutput.close();
            }
            if (pythonProcess != null) {
                pythonProcess.destroy();
                try {
                    pythonProcess.waitFor(5, TimeUnit.SECONDS);
                } catch (InterruptedException e) {
                    pythonProcess.destroyForcibly();
                }
            }
        } catch (IOException e) {
            // Ignore errors during shutdown
        }
        
        executorService.shutdown();
        try {
            if (!executorService.awaitTermination(5, TimeUnit.SECONDS)) {
                executorService.shutdownNow();
            }
        } catch (InterruptedException e) {
            executorService.shutdownNow();
        }
    }
    
    /**
     * Decode a payload using the specified algorithm.
     * 
     * @param type The decoder type ("cipher", "signal", "ecc")
     * @param algorithm The algorithm name
     * @param payload The data to decode
     * @param params Optional parameters for the decoder
     * @return The decoded result, or error message if decoding failed
     */
    public String decode(String type, String algorithm, String payload, Map<String, Object> params) {
        if (!isRunning) {
            try {
                start();
            } catch (IOException e) {
                return "Error: Failed to start Python daemon: " + e.getMessage();
            }
        }
        
        // Generate request ID
        String requestId = generateRequestId();
        CompletableFuture<String> future = new CompletableFuture<>();
        pendingRequests.put(requestId, future);
        
        try {
            // Create request
            DecodeRequest request = new DecodeRequest(type, algorithm, payload, params);
            
            // Serialize to JSON
            String jsonRequest = objectMapper.writeValueAsString(request);
            
            // Write to process input
            writeLock.lock();
            try {
                processInput.write(jsonRequest);
                processInput.newLine();
                processInput.flush();
            } finally {
                writeLock.unlock();
            }
            
            // Wait for response (with timeout)
            try {
                String result = future.get(30, TimeUnit.SECONDS);
                return result;
            } catch (TimeoutException e) {
                pendingRequests.remove(requestId);
                return "Error: Request timeout after 30 seconds";
            } catch (ExecutionException e) {
                pendingRequests.remove(requestId);
                return "Error: " + e.getCause().getMessage();
            }
        } catch (IOException e) {
            pendingRequests.remove(requestId);
            return "Error: I/O error: " + e.getMessage();
        } catch (InterruptedException e) {
            pendingRequests.remove(requestId);
            Thread.currentThread().interrupt();
            return "Error: Request interrupted";
        }
    }
    
    /**
     * Read loop - continuously reads responses from the Python daemon.
     */
    private void readLoop() {
        try {
            String line;
            while (isRunning && (line = processOutput.readLine()) != null) {
                try {
                    // Parse JSON response
                    DecodeResponse response = objectMapper.readValue(line, DecodeResponse.class);
                    
                    // Find the corresponding future and complete it
                    // Since we don't have request IDs in the protocol, we'll use a simple queue
                    // For a production system, you'd want to add request IDs to the protocol
                    synchronized (pendingRequests) {
                        if (!pendingRequests.isEmpty()) {
                            String requestId = pendingRequests.keySet().iterator().next();
                            CompletableFuture<String> future = pendingRequests.remove(requestId);
                            
                            if (response.status != null && response.status.equals("success")) {
                                future.complete(response.result != null ? response.result : "");
                            } else {
                                String errorMsg = response.message != null ? response.message : "Unknown error";
                                future.complete("Error: " + errorMsg);
                            }
                        }
                    }
                } catch (Exception e) {
                    // Invalid JSON response - complete any pending request with error
                    synchronized (pendingRequests) {
                        if (!pendingRequests.isEmpty()) {
                            String requestId = pendingRequests.keySet().iterator().next();
                            CompletableFuture<String> future = pendingRequests.remove(requestId);
                            future.complete("Error: Invalid response from daemon: " + e.getMessage());
                        }
                    }
                }
            }
        } catch (IOException e) {
            // Process ended or I/O error
            isRunning = false;
            // Complete all pending requests with error
            synchronized (pendingRequests) {
                for (CompletableFuture<String> future : pendingRequests.values()) {
                    future.complete("Error: Daemon process ended unexpectedly");
                }
                pendingRequests.clear();
            }
        }
    }
    
    /**
     * Monitor the Python process health.
     */
    private void monitorProcess() {
        try {
            int exitCode = pythonProcess.waitFor();
            isRunning = false;
            // Complete all pending requests with error
            synchronized (pendingRequests) {
                for (CompletableFuture<String> future : pendingRequests.values()) {
                    future.complete("Error: Python daemon exited with code " + exitCode);
                }
                pendingRequests.clear();
            }
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
    
    /**
     * Generate a unique request ID.
     */
    private String generateRequestId() {
        return Long.toString(System.nanoTime());
    }
    
    /**
     * Check if the bridge is running.
     */
    public boolean isRunning() {
        return isRunning && pythonProcess != null && pythonProcess.isAlive();
    }
    
    /**
     * Cleanup on finalization.
     */
    @Override
    protected void finalize() throws Throwable {
        stop();
        super.finalize();
    }
}

