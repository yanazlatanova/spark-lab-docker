# Spark Lab Docker

A Docker-based Apache Spark cluster environment with separate master and worker containers, featuring Python support with pandas and pyarrow for advanced data processing and UDF operations.

## Project Structure

```
spark-lab-docker/
├── docker-compose.yml    # Docker Compose configuration
├── Dockerfile           # Custom Spark image with pandas
├── README.md           
├── scripts/
│   ├── task1.py        # Data processing and SQL operations
│   └── task2.py        # UDF transformations with pandas
└── output/             # Output directory for results
```

## Prerequisites
- Docker
- Docker Compose
- Git (for cloning)

## Architecture Approach

This project uses **Dockerfile** and **docker-compose** to create a distributed Spark cluster with:

- **Master Container** (`spark-master`): Manages the cluster, schedules tasks, provides Web UI
- **Worker Container** (`spark-worker`): Executes tasks assigned by the master

### Key Features:
- **Volume Binding**: The `scripts/` folder is mounted to `/opt/spark/work-dir` in both containers
- **Automatic Updates**: Changes to local files are immediately reflected in containers
- **Task Submission**: Jobs are submitted to the master container using `docker exec`

### How Task Submission Works:
```bash
docker exec spark-master /opt/spark/bin/spark-submit /opt/spark/work-dir/task1.py
```

This command:
1. Executes inside the `spark-master` container
2. Uses Spark's submit script to launch the job
3. Reads the Python file from the mounted `work-dir` volume
4. Distributes execution across available workers in the cluster

## Quick Start

### 1. Clone and Build

```bash
git clone <repository-url>
cd spark-lab-docker

# Build and start the Spark cluster (master + worker)
docker-compose build
docker-compose up -d
```

### 2. Run Tasks

```bash
# Task 1: Data processing and SQL operations
docker exec spark-master /opt/spark/bin/spark-submit /opt/spark/work-dir/task1.py

# Task 2: UDF transformations with pandas  
docker exec spark-master /opt/spark/bin/spark-submit /opt/spark/work-dir/task2.py
```

## 🔧 Development

### Rebuilding After Changes

```bash
# Stop, rebuild, and restart
docker-compose down
docker-compose build
docker-compose up -d
```

### Accessing Spark UI

- **Spark Master UI**: http://localhost:8080
- **Spark Application UI**: http://localhost:4040 (when running jobs)

### Container Management

```bash
# View container logs
docker-compose logs spark-master  # Master logs
docker-compose logs spark-worker  # Worker logs

# Access container shell
docker exec -it spark-master bash  # Access master container
docker exec -it spark-worker bash  # Access worker container

# Stop the environment
docker-compose down
```

## 🐍 Python Dependencies

The custom Docker image includes:

- **numpy**: 1.24.3 (numerical computing)
- **pandas**: 2.0.3 (data manipulation)
- **pyarrow**: 12.0.1 (columnar data processing)

These are automatically installed when building the Docker image.
