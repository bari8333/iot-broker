from kafka import KafkaProducer
import time, random

producer = KafkaProducer(bootstrap_servers='localhost:9092')

while True:
    light = random.randint(80, 150) 
    msg = f"light={light}"
    producer.send('iot_data', msg.encode('utf-8'))
    print("Sent:", msg)
    time.sleep(3)  