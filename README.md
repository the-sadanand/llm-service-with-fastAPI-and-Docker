# LLM Service API

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-green)](https://fastapi.tiangolo.com/)

A production-grade REST API service for text generation powered by Hugging Face's transformer models. This service provides secure, scalable access to language model inference with support for containerized deployment.

## Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Configuration](#configuration)
- [API Documentation](#api-documentation)
- [Usage Examples](#usage-examples)
- [Development](#development)
- [Testing](#testing)
- [Deployment](#deployment)
- [Architecture](#architecture)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## Features

- **Fast & Async**: Built with FastAPI for high-performance async request handling
- **Secure**: API key authentication via request headers
- **Scalable**: Multi-threaded model loading with lazy initialization
- **Containerized**: Docker and Docker Compose support for easy deployment
- **Tested**: Comprehensive unit and integration tests
- **Production-Ready**: Follows industry best practices and standards
- **Interactive API**: Built-in Swagger UI and ReDoc documentation
- **Efficient**: Multi-stage Docker builds for minimal image size

## Prerequisites

- Python 3.10 or higher
- Docker & Docker Compose (for containerized deployment)
- 4GB+ RAM (for model inference)
- CUDA 11.0+ (optional, for GPU acceleration)

## Installation

### Local Development Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd llm-service-updated
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up API key**
   ```bash
   # Create secrets directory if it doesn't exist
   mkdir secrets
   
   # Generate a secure API key (example)
   echo "your-secure-api-key-here" > secrets/api_key.txt
   ```

### Docker Installation

1. **Build the Docker image**
   ```bash
   docker build -t llm-service .
   ```

2. **Ensure secrets are configured**
   ```bash
   echo "your-secure-api-key-here" > secrets/api_key.txt
   ```

## Quick Start

### Running Locally

1. **Start the development server**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Access the API**
   - API Server: `http://localhost:8000`
   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

### Running with Docker Compose

1. **Start all services**
   ```bash
   docker-compose up --build
   ```

2. **Access the service**
   - API: `http://localhost:8000`
   - Swagger UI: `http://localhost:8000/docs`

3. **Stop services**
   ```bash
   docker-compose down
   ```

## Configuration

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `MODEL_NAME` | Hugging Face model identifier | `distilgpt2` | No |
| `PYTHONUNBUFFERED` | Python output buffering | `1` | No |
| `TESTING` | Enable test mode (skip model loading) | `false` | No |

### API Key Configuration

The API key is stored in `secrets/api_key.txt` and is automatically loaded by Docker Compose. For development:

```bash
export API_KEY="your-api-key"
```

## API Documentation

### Interactive Documentation

- **Swagger UI**: Available at `/docs` - Try API endpoints directly
- **ReDoc**: Available at `/redoc` - Alternative documentation interface

### Base URL

```
http://localhost:8000
```

### Endpoints

#### 1. Health Check

**Endpoint**: `GET /health`

Returns the service status.

**Request**
```bash
curl http://localhost:8000/health
```

**Response** (200 OK)
```json
{
  "status": "ok"
}
```

#### 2. Generate Text

**Endpoint**: `POST /generate`

Generates text based on a given prompt using the configured language model.

**Authentication**: Required via `X-API-Key` header

**Request Headers**
```
X-API-Key: your-secure-api-key-here
```

**Request Body**
```json
{
  "prompt": "Explain AI in simple terms",
  "max_new_tokens": 50
}
```

**Parameters**
| Parameter | Type | Description | Default | Constraints |
|-----------|------|-------------|---------|-------------|
| `prompt` | string | Input text for generation | Required | - |
| `max_new_tokens` | integer | Maximum tokens to generate | 50 | 10-200 |

**Response** (200 OK)
```json
{
  "generated_text": "Explain AI in simple terms. AI stands for Artificial Intelligence, which is the capability of machines to learn and improve from experience without explicit programming."
}
```

**Error Responses**

| Status | Error | Cause |
|--------|-------|-------|
| 401 | Invalid API key | Missing or incorrect `X-API-Key` header |
| 422 | Validation Error | Invalid request parameters |
| 500 | Internal Server Error | Model loading or inference failure |

## Usage Examples

### Python Client

```python
import requests

BASE_URL = "http://localhost:8000"
API_KEY = "your-secure-api-key-here"

def generate_text(prompt, max_tokens=50):
    """Generate text using the LLM service."""
    headers = {
        "X-API-Key": API_KEY,
        "Content-Type": "application/json"
    }
    
    payload = {
        "prompt": prompt,
        "max_new_tokens": max_tokens
    }
    
    response = requests.post(
        f"{BASE_URL}/generate",
        json=payload,
        headers=headers
    )
    response.raise_for_status()
    
    return response.json()["generated_text"]

# Example usage
if __name__ == "__main__":
    result = generate_text("What is machine learning?")
    print(result)
```

### cURL

```bash
# Set API key
API_KEY="your-secure-api-key-here"

# Generate text
curl -X POST "http://localhost:8000/generate" \
  -H "X-API-Key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "The future of AI is",
    "max_new_tokens": 75
  }'
```

### JavaScript/Node.js

```javascript
const API_KEY = "your-secure-api-key-here";
const BASE_URL = "http://localhost:8000";

async function generateText(prompt, maxTokens = 50) {
    const response = await fetch(`${BASE_URL}/generate`, {
        method: "POST",
        headers: {
            "X-API-Key": API_KEY,
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            prompt: prompt,
            max_new_tokens: maxTokens
        })
    });

    if (!response.ok) {
        throw new Error(`API error: ${response.status}`);
    }

    const data = await response.json();
    return data.generated_text;
}

// Example usage
generateText("Explain quantum computing")
    .then(result => console.log(result))
    .catch(error => console.error(error));
```

## Development

### Project Structure

```
llm-service-updated/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application
│   ├── auth.py                 # API key authentication
│   ├── model.py                # Model initialization and caching
│   └── schemas.py              # Pydantic models for request/response
├── tests/
│   ├── test_health.py          # Health endpoint tests
│   ├── test_generate.py        # Text generation tests
│   └── __pycache__/
├── secrets/
│   └── api_key.txt             # API key storage
├── docker-compose.yml          # Docker Compose configuration
├── Dockerfile                  # Multi-stage Docker build
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

### Key Components

**main.py**
- FastAPI application setup
- Route handlers for health check and text generation
- Async inference execution using thread pool

**auth.py**
- API key verification middleware
- Secure header-based authentication

**model.py**
- Lazy model initialization
- Thread-safe singleton pattern
- Support for custom model selection via environment variables

**schemas.py**
- Request/response data validation
- Type hints and field constraints

### Code Style

- Follow PEP 8 guidelines
- Use type hints for all functions
- Write docstrings for public functions
- Use async/await for I/O operations

## Testing

### Running Tests

1. **Run all tests**
   ```bash
   TESTING=true pytest tests/ -v
   ```

2. **Run specific test file**
   ```bash
   TESTING=true pytest tests/test_health.py -v
   ```

3. **Run with coverage**
   ```bash
   TESTING=true pytest tests/ --cov=app --cov-report=html
   ```

### Test Files

- **test_health.py**: Validates health check endpoint
- **test_generate.py**: Tests text generation with mocked models

### Writing Tests

```python
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_my_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
```

## Deployment

### Docker Deployment

1. **Build the image**
   ```bash
   docker build -t llm-service:latest .
   ```

2. **Run the container**
   ```bash
   docker run -p 8000:8000 \
     -v $(pwd)/secrets:/run/secrets \
     -e MODEL_NAME=distilgpt2 \
     llm-service:latest
   ```

3. **Push to registry**
   ```bash
   docker tag llm-service:latest your-registry/llm-service:latest
   docker push your-registry/llm-service:latest
   ```

### Docker Compose Deployment

```bash
# Development
docker-compose up

# Production
docker-compose -f docker-compose.yml up -d
```

### Kubernetes (Optional)

For Kubernetes deployment, create deployment manifests:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: llm-service
spec:
  replicas: 3
  selector:
    matchLabels:
      app: llm-service
  template:
    metadata:
      labels:
        app: llm-service
    spec:
      containers:
      - name: llm-service
        image: llm-service:latest
        ports:
        - containerPort: 8000
        env:
        - name: MODEL_NAME
          value: distilgpt2
        resources:
          requests:
            memory: "2Gi"
            cpu: "1"
          limits:
            memory: "4Gi"
            cpu: "2"
```

## Architecture

### Design Patterns

1. **Lazy Initialization**: Model is only loaded when first requested
2. **Thread Safety**: Using locks to ensure safe concurrent access
3. **Async/Await**: Non-blocking I/O operations with FastAPI
4. **Dependency Injection**: FastAPI's `Depends()` for authentication
5. **Multi-stage Docker Build**: Optimized image size and build time

### Request Flow

```
Client Request
    ↓
Authentication (verify_api_key)
    ↓
Request Validation (Pydantic schemas)
    ↓
Model Loading (lazy, thread-safe)
    ↓
Inference (async executor)
    ↓
Response Generation
    ↓
Client Response
```

### Performance Considerations

- **Model Caching**: Model is loaded once and reused
- **Thread Pool Executor**: Inference runs in background thread to avoid blocking
- **Async Handlers**: FastAPI handles concurrent requests efficiently
- **Multi-stage Build**: Reduces Docker image size
- **Lazy Imports**: Dependencies imported only when needed

## Troubleshooting

### Issue: "API key not configured"

**Cause**: API key file not found or not readable

**Solution**:
```bash
# Verify secrets directory and file
ls -la secrets/api_key.txt

# Recreate if needed
mkdir -p secrets
echo "your-api-key" > secrets/api_key.txt
```

### Issue: "Model loading timeout"

**Cause**: Model download or initialization takes too long

**Solution**:
```bash
# Pre-download model
python -c "from transformers import pipeline; pipeline('text-generation', model='distilgpt2')"

# Use smaller model
export MODEL_NAME="distilgpt2"
```

### Issue: "Out of memory"

**Cause**: Model requires more RAM than available

**Solution**:
```bash
# Use lighter model
export MODEL_NAME="gpt2"

# Increase system memory or use GPU
```

### Issue: Docker build fails

**Cause**: Network issues or missing dependencies

**Solution**:
```bash
# Clear Docker cache
docker system prune -a

# Rebuild
docker-compose up --build --no-cache
```

### Checking Logs

```bash
# Docker Compose logs
docker-compose logs -f llm-api

# Show last 100 lines
docker-compose logs --tail=100 llm-api

# Specific container logs
docker logs <container-id>
```

## Performance Tuning

### Inference Optimization

- Adjust `max_new_tokens` to balance quality vs speed
- Use `do_sample=True` for creative outputs
- Consider batch processing for multiple requests

### Infrastructure Optimization

- Enable GPU support in Docker
- Use larger models for production if resources available
- Implement caching layer (Redis) for repeated prompts
- Use load balancer for multiple instances

## Security Considerations

- ✅ API key authentication on all endpoints
- ✅ Input validation via Pydantic schemas
- ✅ No sensitive data in logs
- ⚠️ TODO: Implement rate limiting
- ⚠️ TODO: Add request/response encryption
- ⚠️ TODO: Implement audit logging
- ⚠️ TODO: Add CORS configuration

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Guidelines

- Write tests for new features
- Follow PEP 8 style guide
- Update documentation
- Ensure all tests pass before submitting PR

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

For issues, questions, or contributions:

- 📧 Email: support@example.com
- 🐛 Issues: [GitHub Issues](https://github.com/example/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/example/discussions)

## Changelog

### Version 1.0.0 (Current)
- Initial production release
- FastAPI with async support
- Docker and Docker Compose integration
- Comprehensive API documentation
- Unit and integration tests

## Roadmap

- [ ] Rate limiting and throttling
- [ ] Request/response caching
- [ ] Batch processing endpoint
- [ ] Model fine-tuning support
- [ ] Metrics and monitoring (Prometheus)
- [ ] OpenTelemetry integration
- [ ] GraphQL support
- [ ] WebSocket support for streaming

---

**Last Updated**: January 2026  
**Maintainer**: Development Team  
**Status**: Production Ready
