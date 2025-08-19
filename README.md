# On-Premise Resource Predictor

This provides a way to predict the resources for on-premise key storage solutions. The application analyzes workload parameters and provides recommendations for memory, storage, and CPU requirements.

## Features

- Predicts resource requirements based on workload configuration
- Configurable via environment variables
- Containerized with Docker for easy deployment
- Outputs predictions in JSON format
- Includes health checks and logging

## Quick Start with Docker

### Using Docker Compose (Recommended)

1. Clone the repository:
```bash
git clone https://github.com/PadamSingh-Inda/on_premise_resource_predictor.git
cd on_premise_resource_predictor
```

2. Run with Docker Compose:
```bash
docker-compose up --build
```

3. View predictions in the `./predictions/` directory

### Using Docker directly

1. Build the Docker image:
```bash
docker build -t on-premise-resource-predictor .
```

2. Run the container:
```bash
docker run --rm \
  -e EXPECTED_KEYS=5000 \
  -e AVERAGE_KEY_SIZE_KB=8 \
  -e OPERATIONS_PER_SECOND=200 \
  -e RETENTION_DAYS=90 \
  -v $(pwd)/predictions:/app/output \
  on-premise-resource-predictor
```

## Configuration

The application can be configured using environment variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `EXPECTED_KEYS` | Number of keys expected to be stored | 5000 |
| `AVERAGE_KEY_SIZE_KB` | Average size of each key in KB | 8 |
| `OPERATIONS_PER_SECOND` | Expected operations per second | 200 |
| `RETENTION_DAYS` | Data retention period in days | 90 |
| `OUTPUT_DIR` | Directory to save prediction files | /app/output |

## Running without Docker

1. Install Python 3.11 or later
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

## Output

The application generates predictions in the following format:

```json
{
  "timestamp": "2024-01-01T12:00:00.000000",
  "workload_config": {
    "expected_keys": 5000,
    "average_key_size_kb": 8,
    "operations_per_second": 200,
    "retention_days": 90
  },
  "predicted_resources": {
    "memory_mb": 956.25,
    "storage_gb": 15.04,
    "cpu_cores": 4
  }
}
```

## Docker Image Details

- Base image: Python 3.11 slim
- Non-root user for security
- Health checks included
- Optimized for minimal size
- Supports configurable workloads

## Development

To modify the prediction algorithm, edit the `ResourcePredictor` class in `app.py`. The prediction logic is based on:

- Memory: Base requirements + operational buffer + key cache
- Storage: Base requirements + key storage + logs + buffer
- CPU: Scales with operations per second

## License

This project is open source. See the repository for license details.
