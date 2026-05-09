# =========================
# FILE: tools/broadcast_tools.py
# =========================

from mqtt_manager import publish
import json


def broadcast_command(action):

    topic = "nlpiot/all/control"

    payload = {
        "action": action
    }

    publish(
        topic,
        json.dumps(payload)
    )

    return f"Broadcast '{action}' sent"