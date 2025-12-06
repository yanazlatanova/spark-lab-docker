from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, length, avg

spark = SparkSession.builder \
.appName("AverageWordLength") \
.getOrCreate()

# Set log level to reduce console output
spark.sparkContext.setLogLevel("WARN")

streamingInputDF = spark.readStream \
.format("socket") \
.option("host", "netcat") \
.option("port", 9999) \
.load()

# Tokenize each line into words
words = streamingInputDF.select(explode(split(streamingInputDF.value, " ")).alias("word"))

# Register the DataFrame as a temporary view for SQL queries
words.createOrReplaceTempView("words_table")

# Calculate the average word length using SQL
avgWordLength = spark.sql("""
    SELECT 
        AVG(LENGTH(word)) as avg_word_length,
        COUNT(*) as total_words
    FROM words_table
""")

# Define the Output Sink (Console) with "complete" output mode
query = avgWordLength \
.writeStream \
.outputMode("complete") \
.format("console") \
.option("truncate", "false") \
.start()

# Start and Await Termination
query.awaitTermination()
