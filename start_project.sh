#!/bin/bash

echo "Starting Kafka..."
brew services start kafka

echo "Starting Producer..."
python producer.py &

echo "Starting Spark Streaming..."
spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.13:4.1.1 spark_stream.py &

echo "Starting Streamlit Dashboard..."
streamlit run dashboard.py