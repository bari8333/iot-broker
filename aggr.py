from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'iot_data',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id="iot-group"
)

data = {"temperature": None, "light": None}

print("Listening for IoT data...")

for message in consumer:
    msg = message.value.decode("utf-8")

    if msg.startswith("temperature="):
        data["temperature"] = msg.split("=")[1]
    elif msg.startswith("light="):
        data["light"] = msg.split("=")[1]

    print(json.dumps(data))
