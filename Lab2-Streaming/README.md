# Lab 2 - Spark Structured Streaming

Real-time data processing with Apache Spark Structured Streaming using socket streams.

## Quick Start

### 1. Start the environment
```bash
docker-compose up -d
```

### 2. Open Terminal 1 - Run Spark streaming application
```bash
docker exec spark-master-lab2 /opt/spark/bin/spark-submit --master spark://spark-master:7077 /opt/spark/work-dir/task1.py
```

### 3. Open Terminal 2 - Send streaming data
```bash
docker attach netcat-source
```
Now type your data and press Enter after each line. The data will stream to your Spark application in real-time.

To detach without stopping: Press `Ctrl+P` then `Ctrl+Q`

### 4. Monitor
- **Spark Master UI**: http://localhost:8080
- **Application UI**: http://localhost:4040

### 5. Stop
```bash
docker-compose down
```

## Important Notes
- **Use `--master spark://spark-master:7077`** to connect to the cluster (makes app visible in Spark UI)
- Check **Spark UI at http://localhost:8080** to see running applications

### Restart Everything
```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

