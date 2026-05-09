import socket
import threading
import time
import json
import re

import paho.mqtt.client as mqtt


# =====================================
# MQTT CONFIG
# =====================================

MQTT_BROKER = "broker.hivemq.com"
MQTT_PORT = 1883

EXPERIMENT_ID = "437788"

POLL_INTERVAL = 10


# =====================================
# YOUR REAL FIT NODES
# =====================================

NODES = [

    {
        "name": "m3-100",
        "host": "m3-100.grenoble.iot-lab.info",
        "port": 20000,
        "zone": "france_a"
    },

    {
        "name": "m3-101",
        "host": "m3-101.grenoble.iot-lab.info",
        "port": 20000,
        "zone": "france_b"
    },

    {
        "name": "m3-102",
        "host": "m3-102.grenoble.iot-lab.info",
        "port": 20000,
        "zone": "france_c"
    }

]


# =====================================
# MQTT CLIENT
# =====================================

mqtt_client = mqtt.Client()

mqtt_client.connect(
    MQTT_BROKER,
    MQTT_PORT,
    60
)

mqtt_client.loop_start()

print("[MQTT] Connected to HiveMQ")


# =====================================
# NODE READER
# =====================================

class NodeReader:

    def __init__(self, node):

        self.name = node["name"]

        self.host = node["host"]

        self.port = node["port"]

        self.zone = node["zone"]

        self.sock = None

    # =================================

    def connect(self):

        try:

            self.sock = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            self.sock.settimeout(5)

            self.sock.connect(
                (self.host, self.port)
            )

            print(
                f"[{self.name}] Connected"
            )

            return True

        except Exception as e:

            print(
                f"[{self.name}] Connection Error: {e}"
            )

            return False

    # =================================

    def send_command(self, cmd):

        try:

            self.sock.sendall(
                (cmd + "\n").encode()
            )

            time.sleep(1)

            response = b""

            self.sock.settimeout(2)

            try:

                while True:

                    chunk = self.sock.recv(256)

                    if not chunk:
                        break

                    response += chunk

            except socket.timeout:
                pass

            return response.decode(
                errors="ignore"
            )

        except Exception as e:

            print(
                f"[{self.name}] Command Error: {e}"
            )

            return ""

    # =================================

    def read_temperature(self):

        resp = self.send_command("t")

        match = re.search(
            r"[\d.]+",
            resp
        )

        if match:

            return float(match.group())

        return None


# =====================================
# NODE THREAD
# =====================================

def node_loop(node):

    reader = NodeReader(node)

    if not reader.connect():
        return

    while True:

        try:

            temp = reader.read_temperature()

            if temp:

                payload = {

                    "node": reader.name,

                    "temperature": temp,

                    "zone": reader.zone,

                    "timestamp": time.time()
                }

                topic = f"nlpiot/zone/{reader.zone}/temperature"

                mqtt_client.publish(
                    topic,
                    json.dumps(payload)
                )

                print(
                    f"[{reader.name}] Published -> {temp}"
                )

            time.sleep(POLL_INTERVAL)

        except Exception as e:

            print(
                f"[{reader.name}] Runtime Error: {e}"
            )

            time.sleep(5)


# =====================================
# START THREADS
# =====================================

print("\n[Bridge] Starting...\n")

threads = []

for node in NODES:

    t = threading.Thread(
        target=node_loop,
        args=(node,),
        daemon=True
    )

    t.start()

    threads.append(t)

    time.sleep(1)


# =====================================
# MAIN LOOP
# =====================================

while True:

    time.sleep(1)