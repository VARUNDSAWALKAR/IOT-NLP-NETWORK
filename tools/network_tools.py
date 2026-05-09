# =========================
# FILE: tools/network_tools.py
# =========================

import networkx as nx

G = nx.Graph()

G.add_edges_from([

    ("gateway", "node1"),

    ("gateway", "node2"),

    ("node2", "node3"),

    ("node3", "node4")

])


def network_analysis(start, end):

    path = nx.shortest_path(
        G,
        start,
        end
    )

    return f"Path: {' -> '.join(path)}"