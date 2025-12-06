FROM apache/spark:latest

# Switch to root user for installation
USER root

# Update pip and install packages including Jupyter and PySpark
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir \
    pyspark \
    numpy \
    pandas \
    pyarrow \
    jupyter \
    notebook \
    matplotlib

# Create directory for notebooks
RUN mkdir -p /opt/spark/notebooks && \
    chown -R spark:spark /opt/spark/notebooks

# Switch back to spark user
USER spark

# Set working directory
WORKDIR /opt/spark

# Expose Jupyter port
EXPOSE 8888
