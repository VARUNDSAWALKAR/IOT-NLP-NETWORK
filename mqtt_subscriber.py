# =========================
# FILE: mqtt_subscriber.py
# =========================

import paho.mqtt.client as mqtt

from tools.sensor_tools import update_sensor_data

BROKER = "broker.hivemq.com"
PORT = 1883


def on_connect(client, userdata, flags, rc):

    print("[MQTT] Connected")

    client.subscribe("nlpiot/#")


def on_message(client, userdata, msg):

    payload = msg.payload.decode(errors="ignore")

    print(f"\nTopic: {msg.topic}")
    print(f"Payload: {payload}")

    update_sensor_data(
        msg.topic,
        payload
    )


client = mqtt.Client()

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)

client.loop_forever()