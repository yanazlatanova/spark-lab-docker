from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from pyspark.sql.types import StructType, StructField, StringType, FloatType, IntegerType

spark = SparkSession.builder.appName("RetailStoreInsights").getOrCreate()

data = [
    ('Ulysses', 'Book', 23.17, 16),
    ('Apple', 'Fruit', 2.34, 8),
    ('Pineapple', 'Fruit', 2.57, 1),
    ('Apple', 'Fruit', 2.43, 6),
    ('To Kill a Mockingbird', 'Book', 24.14, 19),
    ('To Kill a Mockingbird', 'Book', 11.18, 11),
    ('Watermelon', 'Fruit', 3.35, 15),
    ('Pride and Prejudice', 'Book', 24.99, 3),
    ('To Kill a Mockingbird', 'Book', 21.82, 17),
    ('Moby Dick', 'Book', 14.83, 20),
    ('Pride and Prejudice', 'Book', 5.03, 16),
    ('Jane Eyre', 'Book', 20.40, 8),
    ('Moby Dick', 'Book', 5.55, 20),
    ('Don Quixote', 'Book', 19.75, 17),
    ('Watermelon', 'Fruit', 2.31, 9),
    ('Hamlet', 'Book', 18.20, 12),
    ('Mango', 'Fruit', 4.10, 7),
    ('1984', 'Book', 16.75, 14),
    ('Strawberry', 'Fruit', 1.90, 25),
    ('War and Peace', 'Book', 22.50, 9),
    ('Orange', 'Fruit', 3.05, 13),
    ('The Great Gatsby', 'Book', 12.30, 10),
    ('Peach', 'Fruit', 2.80, 11),
    ('Grapes', 'Fruit', 2.60, 18),
    ('Pride and Prejudice', 'Book', 9.50, 5)
]

schema = StructType ( [
    StructField("product_name", StringType()),
    StructField("category", StringType()),
    StructField("price", FloatType()),
    StructField("quantity", IntegerType())
])

df = spark.createDataFrame(data, schema)

print("\n=== TASK 1 ===\n")

print(" First 10 rows:")
df.show(10)

print("\n Schema:")
df.printSchema()

print("\n Product names and prices:")
df.select("product_name", "price").show(10)

print("\n Products above $2:")
df.filter(col("price") > 2).show()

print("\n Count by category:")
df.groupBy("category").count().show()

print("\n Average price:")
df.groupBy("product_name").avg("price").show()

print("\n7. With 10% discount:")
df.withColumn("discounted_price", df.price * 0.10).show()

df.createOrReplaceTempView("retail_sales")

print("\n Total products (SQL):")
spark.sql("SELECT COUNT(*) as total FROM retail_sales").show()

print("\n9. Sales by category (SQL):")
spark.sql("""
    SELECT category, 
           SUM(price * quantity) as total_sales,
           COUNT(*) as count
    FROM retail_sales 
    GROUP BY category
""").show()

print("\n Product frequency (SQL):")
spark.sql("""
    SELECT product_name, COUNT(*) as frequency 
    FROM retail_sales 
    GROUP BY product_name 
    ORDER BY frequency DESC
""").show()

spark.stop()
