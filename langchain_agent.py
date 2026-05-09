# =========================
# FILE: langchain_agent.py
# =========================

from langchain_ollama import ChatOllama

from tools.control_tools import control_device
from tools.broadcast_tools import broadcast_command
from tools.network_tools import network_analysis
from tools.sensor_tools import read_sensor


llm = ChatOllama(
    model="phi3"
)

print("\nNLP IoT Management System Started")
print("Type 'exit' to quit\n")


while True:

    query = input("User: ")

    if query.lower() == "exit":
        break

    q = query.lower()

    try:

        # TURN ON
        if "turn on" in q:

            if "zone/c" in q:

                result = control_device(
                    "zone/c",
                    "on"
                )

                print("\nAI:", result)

            else:

                print("\nAI: Unknown node")

        # TURN OFF
        elif "turn off" in q:

            if "all" in q:

                result = broadcast_command("off")

                print("\nAI:", result)

            elif "zone/c" in q:

                result = control_device(
                    "zone/c",
                    "off"
                )

                print("\nAI:", result)

        # TEMPERATURE
        elif "temperature" in q:

            result = read_sensor("zone/b")

            print("\nAI:", result)

        # GAS
        elif "gas" in q:

            result = read_sensor("zone/d")

            print("\nAI:", result)

        # LIGHT
        elif "light" in q:

            result = read_sensor("zone/a")

            print("\nAI:", result)

        # ACTIVE NODES
        elif "active nodes" in q:

            print(
                "\nAI: zone/a, zone/b, zone/c, zone/d active"
            )

        # NETWORK
        elif "shortest path" in q:

            result = network_analysis(
                "node1",
                "gateway"
            )

            print("\nAI:", result)

        # FALLBACK LLM
        else:

            response = llm.invoke(query)

            print("\nAI:", response.content)

    except Exception as e:

        print("\nERROR:", e)