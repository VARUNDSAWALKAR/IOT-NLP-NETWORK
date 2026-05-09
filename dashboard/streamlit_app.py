# =========================
# FILE: dashboard/streamlit_app.py
# =========================

import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

import streamlit as st

from tools.control_tools import control_device
from tools.broadcast_tools import broadcast_command
from tools.network_tools import network_analysis
from tools.sensor_tools import get_all_sensors

st.title("NLP IoT Management System")

query = st.text_input(
    "Enter Command"
)

if st.button("Execute"):

    q = query.lower()

    if "turn on" in q:

        result = control_device(
            "zone/c",
            "on"
        )

        st.success(result)

    elif "turn off all" in q:

        result = broadcast_command(
            "off"
        )

        st.success(result)

    elif "temperature" in q:

        st.json(
            get_all_sensors()
        )

    elif "shortest path" in q:

        result = network_analysis(
            "node1",
            "gateway"
        )

        st.success(result)

    else:

        st.warning(
            "Unknown command"
        )

st.subheader("Live Sensor Data")

st.json(
    get_all_sensors()
)