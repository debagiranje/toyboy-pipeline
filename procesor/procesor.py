import json
import os
from kafka import KafkaConsumer
import psycopg2
import time


broker = os.getenv("KAFKA_BROKER", "redpanda:9092")
db_host = os.getenv("POSTGRES_HOST", "postgres")
db_port = os.getenv("POSTGRES_PORT", "5432")
db_name = os.getenv("POSTGRES_DB", "traffic")
db_user = os.getenv("POSTGRES_USER", "user")
db_password = os.getenv("POSTGRES_PASSWORD", "pass")

consumer = KafkaConsumer(
    "traffic-topic",
    bootstrap_servers=broker,
    value_deserializer=lambda m: json.loads(m.decode("utf-8")),
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="traffic-processor"
)

def connect_with_retry():
    while True:
        try:
            conn = psycopg2.connect(
                host="postgres",
                port=5432,
                dbname="traffic",
                user="user",
                password="pass"
            )
            print("Connected to Postgres!")
            return conn
        except psycopg2.OperationalError:
            print("Postgres not ready, retrying...")
            time.sleep(2)

conn = connect_with_retry()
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

    print("Saved metric:", avg_speed)