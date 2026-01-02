import json
import csv
import paho.mqtt.client as mqtt
from datetime import datetime

broker = "test.mosquitto.org"
topic = "iot/temperature/aruzhan"
file_name = "sensor_data.csv"

with open(file_name, mode="a", newline="") as f:
    writer = csv.writer(f)
    if f.tell() == 0:
        writer.writerow(["time", "temperature", "humidity"])

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_name, mode="a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([time_now, data["temperature"], data["humidity"]])

    print("Received & saved:", data)

client = mqtt.Client()
client.on_message = on_message
client.connect(broker, 1883)
client.subscribe(topic)

print("Subscriber started...")
client.loop_forever()
