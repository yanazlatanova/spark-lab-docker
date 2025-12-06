from pyspark.sql import SparkSession
from pyspark.sql.functions import udf, split, col
from pyspark.sql.types import StringType

# Initialize a Spark session
spark = SparkSession.builder \
.appName("NameInputer") \
.getOrCreate()

# Set log level to reduce console output
spark.sparkContext.setLogLevel("WARN")

# Define a UDF to add first name before and last name after each word
def wrap_with_names(sentence):
    if sentence is None:
        return None
    
    # Split the sentence into words
    words = sentence.split()
    
    # Add first name before and last name after each word
    wrapped_words = []
    for word in words:
        wrapped_word = "yana" + word + "zlatanova"
        wrapped_words.append(wrapped_word)
    
    # Join all wrapped words with commas
    return ",".join(wrapped_words)

# Register the UDF with Spark
wrap_udf = udf(wrap_with_names, StringType())

# Define the streaming input DataFrame to read data from a socket
inputStream = spark.readStream \
.format("socket") \
.option("host", "netcat") \
.option("port", 9999) \
.load()

# Use the UDF to transform the input stream
wrappedStream = inputStream.select(wrap_udf(col("value")).alias("wrapped_sentence"))

# Output the transformed data to the console
query = wrappedStream.writeStream \
.outputMode("append") \
.format("console") \
.option("truncate", "false") \
.start()

# Await termination of the query
query.awaitTermination()
