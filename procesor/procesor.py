from kafka import KafkaConsumer
import json
import psycopg2

consumer = KafkaConsumer(
    'traffic-topic',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

conn = psycopg2.connect(
    dbname="traffic",
    user="user",
    password="pass",
    host="localhost",
    port=5432
)

cur = conn.cursor()

count = 0
total_speed = 0

for message in consumer:
    event = message.value

    count += 1
    total_speed += event["speed"]

    avg_speed = total_speed / count
    
    cur.execute(
        "INSERT INTO metrics (avg_speed, congestion) VALUES (%s, %s)",
        (avg_speed, event["congestion"])
    )
    conn.commit()

    print("Saved:", avg_speed)