from kafka import KafkaProducer
import time, random

producer = KafkaProducer(bootstrap_servers='localhost:9092')

while True:
    temp = random.randint(20, 30)  
    msg = f"temperature={temp}"
    producer.send('iot_data', msg.encode('utf-8'))
    print("Sent:", msg)
    time.sleep(2)  
