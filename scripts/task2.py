from pyspark.sql import SparkSession
from pyspark.sql.functions import udf, pandas_udf, col
from pyspark.sql.types import StructType, StructField, StringType, FloatType, IntegerType
import pandas as pd

spark = SparkSession.builder.appName("UDFTransformation").getOrCreate()

# Python UDF
@udf(returnType=IntegerType() )
def multiply_by_three(x:int) -> int:
    return x * 3

# Pandas UDF
@pandas_udf(returnType=IntegerType())
def subtract_two(s: pd.Series) -> pd.Series:
    return s - 2

df = spark.createDataFrame([(4,), (5,), (6,)], ["number"])
print("1. Original:")
df.show()

# Apply UDFs
df = df.withColumn("tripled", multiply_by_three(col("number")))
print("After multiply by 3:")
df.show()


df = df.withColumn("minus_two", subtract_two(col("number")))
print("After subtract 2:")
df.show()

spark.stop()
