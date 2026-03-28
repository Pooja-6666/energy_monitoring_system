from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, StringType, IntegerType

spark = SparkSession.builder \
    .appName("EnergyMonitoring") \
    .getOrCreate()

schema = StructType() \
    .add("device", StringType()) \
    .add("energy_usage", IntegerType())

df = spark \
    .readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "energy_topic") \
    .option("startingOffsets", "earliest") \
    .load()

json_df = df.selectExpr("CAST(value AS STRING)")

parsed_df = json_df.select(
    from_json(col("value"), schema).alias("data")
).select("data.*")

alerts = parsed_df.filter(col("energy_usage") > 500)

# Write processed stream to folder
query = alerts.writeStream \
    .outputMode("append") \
    .format("csv") \
    .option("path", "energy_output") \
    .option("checkpointLocation", "checkpoint") \
    .trigger(processingTime="5 seconds") \
    .start()

query.awaitTermination()