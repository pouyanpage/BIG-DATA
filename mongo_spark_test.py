
from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("MongoDBReadTest")
    .master("local[*]")
    .getOrCreate()
)

df = (
    spark.read
    .format("mongodb")
    .option("database", "ecommerce")
    .option("collection", "spark_test")
    .load()
)

print("Data successfully read from MongoDB!")

df.show()

spark.stop()
