import paho.mqtt.client as mqtt

BROKER = "mqtt-broker"
PORT = 1883
TOPIC = "iot/sensors/temperature"
def on_connect(client, userdata, flags, rc):
    print(f"Connected with result code {rc}")


def on_message(client, userdata, message):
    print(f"Received message: {message.payload.decode()} on topic {message.topic}")

client = mqtt.Client("subscriber")
client.connect(BROKER, PORT, 60)
client.subscribe(TOPIC)
client.on_message = on_message

client.loop_forever()
client.on_connect = on_connect
