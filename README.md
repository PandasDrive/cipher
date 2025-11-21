# Cipher Decryption System

A comprehensive, enterprise-grade cipher decryption and cryptanalysis platform designed for Intelligence Community operations. This system provides advanced decryption capabilities, distributed processing, and secure communication channels for analyzing encrypted communications.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Security Considerations](#security-considerations)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Supported Cipher Types](#supported-cipher-types)
- [Usage Examples](#usage-examples)
- [Distributed Processing](#distributed-processing)
- [API Documentation](#api-documentation)
- [Configuration](#configuration)
- [Testing](#testing)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [Documentation](#documentation)
- [License](#license)

## Overview

The Cipher Decryption System is a modular, scalable platform for decrypting and analyzing various cipher types commonly encountered in intelligence operations. The system is designed to handle large-scale decryption tasks through distributed processing while maintaining strict security and audit requirements.

### Key Capabilities

- **Multi-Cipher Support**: Decrypts classical and modern cipher types
- **Cryptanalysis Tools**: Frequency analysis, pattern recognition, and brute-force capabilities
- **Distributed Architecture**: Scalable processing across multiple nodes
- **Secure Communication**: Encrypted channels for inter-node communication
- **Audit Logging**: Comprehensive logging for compliance and forensics
- **RESTful API**: Programmatic access for integration with other systems
- **Command-Line Interface**: Interactive and batch processing modes

## Features

### Core Decryption Engine
- Automatic cipher type detection
- Multi-threaded decryption processing
- Configurable timeout and resource limits
- Progress tracking and status reporting

### Cryptanalysis Suite
- Frequency analysis (monogram, bigram, trigram)
- Pattern matching and recognition
- Dictionary-based attacks
- Statistical analysis tools
- Key space exploration

### Distributed Processing
- Master-worker architecture
- Load balancing and task distribution
- Fault tolerance and recovery
- Resource monitoring and management
- Queue-based task management

### Security Features
- End-to-end encryption for all communications
- Role-based access control (RBAC)
- Secure key management
- Audit trail generation
- Data sanitization and secure deletion

### Integration Capabilities
- RESTful API with OpenAPI/Swagger documentation
- Message queue integration (RabbitMQ, Kafka)
- Database connectors (PostgreSQL, MongoDB)
- File system watchers for automated processing
- Webhook support for event notifications

## Architecture

### System Components

```
┌─────────────────────────────────────────────────────────────┐
│                    Client Applications                        │
│  (CLI, Web UI, API Clients, Integration Services)            │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                    API Gateway                                │
│  (Authentication, Rate Limiting, Request Routing)             │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                 Decryption Service Layer                      │
│  (Cipher Detection, Task Management, Result Aggregation)      │
└───────────┬───────────────────────────────┬──────────────────┘
            │                               │
┌───────────▼──────────┐      ┌────────────▼──────────────┐
│  Decryption Engine   │      │   Cryptanalysis Engine    │
│  (Cipher Processors)  │      │  (Analysis Tools)          │
└───────────┬──────────┘      └────────────┬──────────────┘
            │                               │
┌───────────▼───────────────────────────────▼──────────────┐
│              Distributed Processing Layer                  │
│  (Task Queue, Worker Pool, Load Balancer)                  │
└───────────┬───────────────────────────────┬────────────────┘
            │                               │
┌───────────▼──────────┐      ┌────────────▼──────────────┐
│   Worker Nodes       │      │   Worker Nodes            │
│   (Processing Units) │      │   (Processing Units)      │
└──────────────────────┘      └──────────────────────────┘
```

### Technology Stack

- **Language**: Python 3.11+ (primary), with optional C++ extensions for performance-critical components
- **Framework**: FastAPI for REST API, asyncio for concurrent processing
- **Message Queue**: RabbitMQ or Apache Kafka for distributed task management
- **Database**: PostgreSQL for metadata, Redis for caching
- **Containerization**: Docker and Kubernetes for deployment
- **Monitoring**: Prometheus, Grafana for metrics and observability
- **Security**: TLS/SSL, OAuth2, JWT for authentication

## Security Considerations

### Classification and Handling

This system is designed for handling classified information. All deployments must comply with:

- **Data Classification**: Support for multiple classification levels (UNCLASSIFIED, CONFIDENTIAL, SECRET, TOP SECRET)
- **Access Controls**: Mandatory authentication and authorization at all access points
- **Encryption**: All data in transit and at rest must be encrypted
- **Audit Requirements**: Comprehensive logging of all operations with tamper-proof storage
- **Network Isolation**: Support for air-gapped and isolated network deployments

### Security Best Practices

1. **Key Management**: Use hardware security modules (HSM) for key storage
2. **Network Security**: Deploy behind firewalls with strict ingress/egress rules
3. **Regular Updates**: Maintain security patches and vulnerability scanning
4. **Incident Response**: Automated alerting and response procedures
5. **Personnel Security**: Role-based access with regular access reviews

### Compliance

- NIST Cybersecurity Framework alignment
- Intelligence Community Directive (ICD) compliance
- FISMA requirements for federal systems
- STIG compliance for security configurations

## Installation

### Prerequisites

- Python 3.11 or higher
- PostgreSQL 14+ (for metadata storage)
- Redis 6+ (for caching and task queues)
- Docker and Docker Compose (for containerized deployment)
- Kubernetes cluster (for distributed deployment)

### Standard Installation

```bash
# Clone the repository
git clone https://github.com/org/cipher-decryption.git
cd cipher-decryption

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### Docker Installation

```bash
# Build the Docker image
docker build -t cipher-decryption:latest .

# Run with docker-compose
docker-compose up -d
```

### Kubernetes Deployment

```bash
# Apply Kubernetes manifests
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secrets.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

## Quick Start

### Basic Usage

```bash
# Decrypt a simple Caesar cipher
cipher-decrypt --type caesar --key 3 --input encrypted.txt --output decrypted.txt

# Auto-detect cipher type
cipher-decrypt --auto-detect --input encrypted.txt --output decrypted.txt

# Use cryptanalysis to break unknown cipher
cipher-analyze --input encrypted.txt --output analysis.json
```

### Python API

```python
from cipher_decryption import DecryptionEngine, CipherType

# Initialize the engine
engine = DecryptionEngine()

# Decrypt a message
result = engine.decrypt(
    ciphertext="KHOOR ZRUOG",
    cipher_type=CipherType.CAESAR,
    key=3
)

print(result.plaintext)  # "HELLO WORLD"
```

### REST API

```bash
# Start the API server
cipher-api --host 0.0.0.0 --port 8080

# Submit a decryption task
curl -X POST http://localhost:8080/api/v1/decrypt \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "ciphertext": "KHOOR ZRUOG",
    "cipher_type": "caesar",
    "key": 3
  }'
```

## Supported Cipher Types

### Classical Ciphers
- **Caesar Cipher**: Shift cipher with configurable rotation
- **Vigenère Cipher**: Polyalphabetic substitution cipher
- **Substitution Cipher**: Monoalphabetic and polyalphabetic variants
- **Transposition Cipher**: Columnar, rail fence, and route ciphers
- **Playfair Cipher**: Digraphic substitution cipher
- **Hill Cipher**: Matrix-based substitution cipher
- **Affine Cipher**: Combination of multiplicative and additive ciphers

### Modern Ciphers
- **XOR Cipher**: Bitwise XOR encryption
- **Base64/Base32**: Encoding schemes (when used as obfuscation)
- **ROT13/ROT47**: Rotation ciphers

### Analysis Tools
- Frequency analysis (English and other languages)
- Index of Coincidence (IC) calculation
- Chi-squared statistical tests
- Dictionary attacks
- Pattern recognition
- Known plaintext attacks

## Usage Examples

### Example 1: Breaking a Caesar Cipher

```python
from cipher_decryption import DecryptionEngine, AnalysisEngine

engine = DecryptionEngine()
analyzer = AnalysisEngine()

# Analyze ciphertext
analysis = analyzer.analyze("KHOOR ZRUOG")

# Try all possible shifts
for shift in range(26):
    result = engine.decrypt(
        ciphertext="KHOOR ZRUOG",
        cipher_type=CipherType.CAESAR,
        key=shift
    )
    if analyzer.is_likely_english(result.plaintext):
        print(f"Key: {shift}, Plaintext: {result.plaintext}")
```

### Example 2: Vigenère Cipher Attack

```python
from cipher_decryption import VigenereAnalyzer

analyzer = VigenereAnalyzer()

# Automatically determine key length and decrypt
result = analyzer.break_vigenere(
    ciphertext="encrypted_text_here",
    max_key_length=20
)

print(f"Key: {result.key}")
print(f"Plaintext: {result.plaintext}")
print(f"Confidence: {result.confidence}")
```

### Example 3: Distributed Processing

```python
from cipher_decryption import DistributedDecryptionClient

client = DistributedDecryptionClient(
    master_node="https://cipher-master.example.com"
)

# Submit large batch job
job = client.submit_batch_decryption(
    ciphertexts=["cipher1", "cipher2", "cipher3"],
    cipher_type="auto-detect",
    priority="high"
)

# Monitor progress
while not job.is_complete():
    status = job.get_status()
    print(f"Progress: {status.progress}%")
    time.sleep(5)

# Retrieve results
results = job.get_results()
```

## Distributed Processing

### Architecture

The distributed processing system uses a master-worker pattern:

1. **Master Node**: Receives tasks, distributes to workers, aggregates results
2. **Worker Nodes**: Process decryption tasks, report results back to master
3. **Message Queue**: Manages task distribution and result collection
4. **Load Balancer**: Distributes load across available workers

### Configuration

```yaml
# config/distributed.yaml
master:
  host: "cipher-master.example.com"
  port: 8080
  ssl_enabled: true

workers:
  min_workers: 2
  max_workers: 10
  auto_scale: true

queue:
  type: "rabbitmq"  # or "kafka"
  host: "queue.example.com"
  exchange: "cipher_tasks"
  
security:
  tls_cert: "/path/to/cert.pem"
  tls_key: "/path/to/key.pem"
  auth_token: "${AUTH_TOKEN}"
```

### Worker Deployment

```bash
# Start a worker node
cipher-worker \
  --master https://cipher-master.example.com \
  --worker-id worker-001 \
  --max-concurrent-tasks 4 \
  --log-level INFO
```

## API Documentation

### REST API Endpoints

#### POST `/api/v1/decrypt`
Decrypt a single ciphertext.

**Request:**
```json
{
  "ciphertext": "encrypted text",
  "cipher_type": "caesar",
  "key": 3,
  "options": {
    "preserve_formatting": true,
    "language": "en"
  }
}
```

**Response:**
```json
{
  "task_id": "uuid-here",
  "status": "completed",
  "plaintext": "decrypted text",
  "confidence": 0.95,
  "processing_time_ms": 123
}
```

#### POST `/api/v1/analyze`
Analyze ciphertext to determine cipher type and attempt decryption.

#### GET `/api/v1/tasks/{task_id}`
Get status and results of a decryption task.

#### POST `/api/v1/batch`
Submit multiple decryption tasks in a single request.

Full API documentation available at `/api/docs` when the server is running (Swagger UI).

## Configuration

### Environment Variables

```bash
# Database
DATABASE_URL=postgresql://user:pass@localhost/cipher_db
REDIS_URL=redis://localhost:6379

# Security
SECRET_KEY=your-secret-key-here
JWT_SECRET=your-jwt-secret
ENCRYPTION_KEY=your-encryption-key

# Distributed Processing
MASTER_NODE_URL=https://cipher-master.example.com
WORKER_NODE_ID=worker-001
MAX_CONCURRENT_TASKS=4

# Logging
LOG_LEVEL=INFO
LOG_FILE=/var/log/cipher-decryption.log
AUDIT_LOG_FILE=/var/log/cipher-audit.log
```

### Configuration Files

Configuration files are located in `config/`:
- `config/default.yaml`: Default settings
- `config/production.yaml`: Production overrides
- `config/security.yaml`: Security-specific settings
- `config/distributed.yaml`: Distributed processing configuration

## Testing

### Unit Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=cipher_decryption --cov-report=html

# Run specific test suite
pytest tests/test_caesar_cipher.py
```

### Integration Tests

```bash
# Run integration tests (requires database and Redis)
pytest tests/integration/

# Run with Docker Compose
docker-compose -f docker-compose.test.yml up --abort-on-container-exit
```

### Performance Tests

```bash
# Benchmark decryption performance
pytest tests/performance/ --benchmark-only
```

## Deployment

### Production Deployment Checklist

- [ ] Configure database with proper credentials
- [ ] Set up SSL/TLS certificates
- [ ] Configure firewall rules
- [ ] Set up monitoring and alerting
- [ ] Configure backup and recovery procedures
- [ ] Set up log aggregation
- [ ] Configure security scanning
- [ ] Perform security audit
- [ ] Load testing and capacity planning
- [ ] Documentation review

### Monitoring

The system exposes metrics at `/metrics` endpoint (Prometheus format):

- `cipher_decryption_requests_total`: Total decryption requests
- `cipher_decryption_duration_seconds`: Processing time histogram
- `cipher_decryption_errors_total`: Error count by type
- `cipher_worker_tasks_active`: Active tasks per worker
- `cipher_queue_size`: Task queue size

### Logging

Structured logging in JSON format:
- Application logs: Operations and errors
- Audit logs: All decryption operations with user, timestamp, and classification
- Security logs: Authentication, authorization, and security events

## Contributing

### Development Setup

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/new-cipher-type`
3. Make changes and add tests
4. Ensure all tests pass: `pytest`
5. Run linter: `flake8 cipher_decryption/`
6. Submit a pull request

### Code Standards

- Follow PEP 8 style guide
- Type hints required for all functions
- Docstrings for all public functions and classes
- Minimum 80% test coverage for new code
- Security review required for cryptographic code

### Adding New Cipher Types

1. Create cipher class inheriting from `BaseCipher`
2. Implement `encrypt()` and `decrypt()` methods
3. Add cryptanalysis tools if applicable
4. Write comprehensive tests
5. Update documentation

## Documentation

### Additional Documentation

- [Architecture Deep Dive](docs/architecture.md)
- [Security Guide](docs/security.md)
- [Deployment Guide](docs/deployment.md)
- [API Reference](docs/api-reference.md)
- [Cipher Algorithms](docs/ciphers.md)
- [Cryptanalysis Methods](docs/cryptanalysis.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Training Materials](docs/training/)

### For Intelligence Community Users

- [IC-Specific Configuration](docs/ic-configuration.md)
- [Classification Handling](docs/classification.md)
- [Compliance Requirements](docs/compliance.md)
- [Operational Procedures](docs/operations.md)

## License

This software is classified and distributed under appropriate security classifications. Unauthorized distribution is prohibited.

---

**Contact**: For support, security issues, or questions, contact the development team through approved channels.

**Version**: 1.0.0  
**Last Updated**: 2024
