# =========================
# FILE: test_tools.py
# =========================

from tools.control_tools import control_device
from tools.broadcast_tools import broadcast_command
from tools.network_tools import network_analysis

print(
    control_device(
        "zone/c",
        "on"
    )
)

print(
    broadcast_command(
        "off"
    )
)

print(
    network_analysis(
        "node1",
        "gateway"
    )
)