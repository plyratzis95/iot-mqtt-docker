from fastapi import FastAPI
from pydantic import BaseModel
import os
import paho.mqtt.client as mqtt

broker = os.environ.get("MQTT_BROKER", "mqtt-broker")
port = int(os.environ.get("MQTT_PORT", 1883))
topic = os.environ.get("MQTT_TOPIC", "sensors")

app = FastAPI()
data_store = []  # εδώ θα μαζεύουμε τα μηνύματα

def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    print(f"Received: {payload}")
    data_store.append({"topic": msg.topic, "message": payload})

client = mqtt.Client()
client.on_message = on_message
client.connect(broker, port)
client.subscribe(topic)
client.loop_start()

class SensorData(BaseModel):
    topic: str
    message: str

@app.post("/publish")
def publish(data: SensorData):
    # Αποθηκεύουμε και τα χειροκίνητα POSTs
    data_store.append(data.dict())
    # Στέλνουμε το μήνυμα και στον broker
    client.publish(data.topic, data.message)
    return {"status": "ok", "received": data.dict()}

@app.get("/data")
def get_data():
    return data_store
