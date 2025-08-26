import os
import time
import paho.mqtt.client as mqtt
import random

broker = os.environ.get("MQTT_BROKER", "mqtt-broker")
port = int(os.environ.get("MQTT_PORT", 1883))
topic = os.environ.get("MQTT_TOPIC", "sensors")

client = mqtt.Client()

# κάνουμε retry μέχρι να συνδεθεί
while True:
    try:
        client.connect(broker, port)
        print(f"✅ Connected to {broker}:{port}")
        break
    except Exception as e:
        print(f"⏳ Waiting for broker... {e}")
        time.sleep(2)

client.loop_start()

while True:
    # παράγει τυχαία θερμοκρασία μεταξύ 18 και 30 βαθμών
    temperature = round(random.uniform(18.0, 30.0), 2)
    msg = f"{temperature}"
    client.publish(topic, msg)
    print(f"🌡️ Published temperature: {msg} °C")
    time.sleep(5)
