# =========================
# FILE: tools/control_tools.py
# =========================

from mqtt_manager import publish
import json


def control_device(node, action):

    topic = f"nlpiot/{node}/control"

    payload = {
        "node": node,
        "action": action
    }

    publish(
        topic,
        json.dumps(payload)
    )

    return f"{action} command sent to {node}"