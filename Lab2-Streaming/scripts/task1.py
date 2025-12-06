from pyspark.sql import SparkSession

# Create a SparkSession
spark = SparkSession.builder \
.appName("SimpleStructuredStreaming") \
.getOrCreate()

# Set log level to reduce console output
spark.sparkContext.setLogLevel("WARN")

# Define the Input Source (Socket)
streamingInputDF = spark.readStream \
.format("socket") \
.option("host", "netcat") \
.option("port", 9999) \
.load()

# Define the Output Sink (Console) with "append" output mode
query = streamingInputDF \
.writeStream \
.outputMode("append") \
.format("console") \
.start()

# Start and Await Termination
query.awaitTermination()