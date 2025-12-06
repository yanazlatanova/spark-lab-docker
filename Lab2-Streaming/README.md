# Lab 2 - Spark Structured Streaming

Real-time data processing with Apache Spark Structured Streaming using socket streams.

## Quick Start

### 1. Start the environment
```bash
cd Lab2-Streaming
docker-compose up -d
```

### 2. Run your streaming application (connects to cluster)
```bash
docker exec spark-master-lab2 /opt/spark/bin/spark-submit --master spark://spark-master:7077 /opt/spark/work-dir/task1.py
```

### 3. Send data (in another terminal)
Type data directly into the netcat connection or use echo:
```bash
echo "hello world" | docker exec -i netcat-source nc netcat 9999
```

### 4. Monitor
- **Spark Master UI**: http://localhost:8080
- **Application UI**: http://localhost:4040

## Stop
```bash
docker-compose down
```
## Stop
```bash
docker-compose down
```

## Important Notes
- **Use `--master spark://spark-master:7077`** to connect to the cluster (makes app visible in Spark UI)
- Check **Spark UI at http://localhost:8080** to see running applications
- Application details at **http://localhost:4040** when job is running

### Spark UI
- **Master UI**: http://localhost:8080
- **Streaming UI**: http://localhost:4040 (when job is running)

### Container Logs
```bash
# View netcat logs
docker logs netcat-source

# View Spark master logs
docker logs spark-master-lab2

# View Spark worker logs
docker logs spark-worker-lab2
```

## Troubleshooting

### "Connection refused" error
Make sure the netcat container is running:
```bash
docker ps | grep netcat
```

### Streaming job not receiving data
1. Ensure netcat is running: `docker ps`
2. Check if you're typing in the correct terminal (netcat)
3. Verify the host in the code is "netcat" (not "localhost")

### Restart Everything
```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

## 📚 Key Concepts

### Socket Source
Reads data from a TCP socket. Useful for testing and learning, but not for production.

### Streaming DataFrame
A DataFrame that represents unbounded data streams.

### Output Modes
- **Complete**: Entire result table is output (for aggregations)
- **Append**: Only new rows since last trigger
- **Update**: Only rows that were updated

### Triggers
Controls how often the streaming query should process data (default: as fast as possible).

## Next Steps

After mastering basic streaming:
1. Explore Kafka integration
2. Learn about windowed aggregations
3. Implement stateful streaming operations
4. Work with event-time processing
