# =========================
# FILE: test_mqtt.py
# =========================

from mqtt_manager import publish

publish(
    "nlpiot/test",
    "Hello MQTT"
)

print("MQTT test successful")