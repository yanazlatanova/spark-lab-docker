from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split

# Create a SparkSession
spark = SparkSession.builder \
.appName("CompleteModeExample") \
.getOrCreate()

# Set log level to reduce console output
spark.sparkContext.setLogLevel("WARN")

# Define the Input Source (Socket)
streamingInputDF = spark.readStream \
.format("socket") \
.option("host", "netcat") \
.option("port", 9999) \
.load()
# Tokenize each line into words and count them
words = streamingInputDF.select(explode(split(streamingInputDF.value, " ")).alias("word"))
wordCounts = words.groupBy("word").count()
# Define the Output Sink (Console) with "complete" output mode
query = wordCounts \
.writeStream \
.outputMode("complete") \
.format("console") \
.start()
# Start and Await Termination
query.awaitTermination()