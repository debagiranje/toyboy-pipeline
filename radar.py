import time, random, json

while True:
    event = {
        "vehicle_id": random.randint(1, 1000),
        "speed": random.randint(20, 80),
        "congestion": random.random()
    }
    print(json.dumps(event))
    time.sleep(1)