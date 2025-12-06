from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, cast

spark = SparkSession.builder \
.appName("FilterEvenNumbers") \
.getOrCreate()

# Set log level to reduce console output
spark.sparkContext.setLogLevel("WARN")

streamingInputDF = spark.readStream \
.format("socket") \
.option("host", "netcat") \
.option("port", 9999) \
.load()

# Split input into individual numbers
numbers = streamingInputDF.select(explode(split(streamingInputDF.value, " ")).alias("number"))

# Register the DataFrame as a temporary view for SQL queries
numbers.createOrReplaceTempView("numbers_table")

# Use SQL to filter only even numbers
result = spark.sql("""
    SELECT
        CAST(number AS INT) as even_numbers
    FROM numbers_table
    WHERE CAST(number AS INT) % 2 = 0
""")

# Define the Output Sink (Console) with "append" output mode
query = result \
.writeStream \
.outputMode("append") \
.format("console") \
.option("truncate", "false") \
.start()

# Start and Await Termination
query.awaitTermination()