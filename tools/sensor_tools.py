# =========================
# FILE: tools/sensor_tools.py
# =========================

import json

sensor_cache = {}


def update_sensor_data(topic, payload):

    try:

        sensor_cache[topic] = json.loads(payload)

    except:

        sensor_cache[topic] = payload


def read_sensor(node):

    climate_topic = f"nlpiot/{node}/climate"

    gas_topic = f"nlpiot/{node}/gas"

    light_topic = f"nlpiot/{node}/light"

    if climate_topic in sensor_cache:

        return sensor_cache[climate_topic]

    if gas_topic in sensor_cache:

        return sensor_cache[gas_topic]

    if light_topic in sensor_cache:

        return sensor_cache[light_topic]

    return "No sensor data available"


def get_all_sensors():

    return sensor_cache