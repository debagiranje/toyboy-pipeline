from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'traffic-topic',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

count = 0
total_speed = 0

for message in consumer:
    event = message.value

    count += 1
    total_speed += event["speed"]

    avg_speed = total_speed / count

    print({
        "avg_speed": avg_speed,
        "last_speed": event["speed"]
    })