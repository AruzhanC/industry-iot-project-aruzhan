import random
import time
import json
import paho.mqtt.client as mqtt

broker = "test.mosquitto.org"
topic = "iot/temperature/aruzhan"

client = mqtt.Client()
client.connect(broker, 1883)

print(" Sensor started...")

while True:
    data = {
        "temperature": round(random.uniform(20, 30), 2),
        "humidity": round(random.uniform(40, 70), 2)
    }

    client.publish(topic, json.dumps(data))
    print("Sent:", data)
    time.sleep(5)
