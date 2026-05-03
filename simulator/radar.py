from kafka import KafkaProducer
import json, time, random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

while True:
    event = {
        "vehicle_id": random.randint(1, 1000),
        "speed": random.randint(20, 80),
        "congestion": random.random()
    }

    producer.send("traffic-topic", event)
    print("Sent:", event)

    time.sleep(1)