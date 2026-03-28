from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

devices = ["AC", "Fridge", "WashingMachine", "Heater", "TV"]

while True:
    data = {
        "device": random.choice(devices),
        "energy_usage": random.randint(100, 2000)
    }

    producer.send("energy_topic", data)

    print("Sent:", data)

    time.sleep(2)