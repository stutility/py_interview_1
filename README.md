# Interview API Project

A sample Python API project for technical interview assessment.

## Overview

This project contains a FastAPI-based REST API with:
- User and Product management endpoints
- PostgreSQL database integration
- AWS S3 file upload capabilities
- Snowflake data warehouse integration
- Docker and Kubernetes deployment configurations

## Getting Started

### Prerequisites

- Python 3.11+
- Docker and Docker Compose
- PostgreSQL (or use Docker)

### Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   uvicorn src.main:app --reload
   ```

### Using Docker

```bash
docker-compose up --build
```

## API Endpoints

- `GET /` - Welcome message
- `GET /health` - Health check
- `GET /users/{user_id}` - Get user by ID
- `POST /users` - Create new user
- `GET /users` - List all users
- `DELETE /users/{user_id}` - Delete user
- `GET /products/{product_id}` - Get product by ID
- `POST /products` - Create new product
- `GET /products` - List all products
- `POST /upload/{filename}` - Upload file to S3

## Running Tests

```bash
pytest tests/
```

## Project Structure

```
├── src/
│   ├── main.py              # FastAPI application
│   ├── models/              # Data models and DTOs
│   ├── services/            # Business logic
│   ├── database/            # Database access layer
│   ├── aws/                 # AWS integrations
│   └── integrations/        # External integrations (Snowflake)
├── tests/                   # Test files
├── k8s/                     # Kubernetes manifests
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Configuration

Configuration is managed through environment variables. See `docker-compose.yml` for available options.

## Deployment

### Docker

Build and run with Docker Compose:
```bash
docker-compose up -d
```

### Kubernetes

Apply the manifests:
```bash
kubectl apply -f k8s/
```
