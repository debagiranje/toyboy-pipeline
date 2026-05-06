import json
import os
import time
import random
from kafka import KafkaProducer

broker = os.getenv("KAFKA_BROKER", "redpanda:9092")

producer = KafkaProducer(
    bootstrap_servers=broker,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

print("BRATE EVO samo sto nisaSAM U LOOPu")

while True:
    event = {
        "vehicle_id": random.randint(1, 1000),
        "speed": random.randint(20, 80),
        "congestion": random.random()
    }
    producer.send("traffic-topic", event)
    print("Sent2:", event)
    time.sleep(1)