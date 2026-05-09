# =========================
# FILE: mqtt_manager.py
# =========================

import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
PORT = 1883

client = mqtt.Client()

client.connect(BROKER, PORT)
client.loop_start()


def publish(topic, message):

    client.publish(topic, message)

    print(f"[MQTT] Published -> {topic}")