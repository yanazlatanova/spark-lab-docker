FROM apache/spark:latest

# Switch to root user for installation
USER root

# Update pip and install compatible versions
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir numpy==1.24.3 pandas==2.0.3 pyarrow==12.0.1

# Switch back to spark user
USER spark

# Set working directory
WORKDIR /opt/spark