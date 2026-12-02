import math
from graph import Node, Edge, Graph

# ID, Name, Abbreviation, Operating Hours, Power Demand
from graph import Node, Edge, Graph

# ID, Name, Abbreviation, Node Type

NODE_DATA = [
    (0, "CSM", "CSM", "Building"),
    (1, "Administration Building", "ADMIN", "Building"),
    (2, "School of Management", "SOM", "Building"),
    (3, "EBL Dormitory", "EBL", "Building"),
    (4, "Carim", "CARIM", "Building"),
    (5, "Cultural Complex", "CCOM", "Building"),
    (6, "Sports Complex / DHK", "SCOM", "Building"),
    (7, "Library", "LIB", "Building"),
    (8, "Kalimudan", "KAL", "Building"),

    (9, "Intersection 1", "INT01", "Intersection"),
    (10, "Intersection 2", "INT02", "Intersection"),
    (11, "Intersection 3", "INT03", "Intersection"),
    (12, "Intersection 4", "INT04", "Intersection"),
    (13, "Intersection 5", "INT05", "Intersection"),
    (14, "Intersection 6", "INT06", "Intersection"),
    (15, "Intersection 7", "INT07", "Intersection"),
    (16, "Intersection 8", "INT08", "Intersection"),
    (17, "Intersection 9", "INT09", "Intersection"),
    (18, "Intersection 10", "INT10", "Intersection"),
    (19, "Intersection 11", "INT11", "Intersection"),
    (20, "Intersection 12", "INT12", "Intersection"),
    (21, "Intersection 13", "INT13", "Intersection"),
    (22, "Intersection 14", "INT14", "Intersection"),
    (23, "Intersection 15", "INT15", "Intersection")
]


# Edge ID, Source, Destination, Distance (m), Bidirectional
# True  = Two-way road
# False = One-way road
EDGE_DATA = [
    ("E01", "INT14", "INT13", 393, True),
    ("E02", "INT14", "INT11", 215, True),
    ("E03", "INT13", "INT12", 163, True),
    ("E04", "INT11", "INT15", 57, True),
    ("E05", "INT15", "INT12", 73, True),
    ("E06", "INT15", "SCOM", 12, True),

    ("E07", "INT11", "INT10", 247, True),
    ("E08", "INT10", "CSM", 15, True),
    ("E09", "INT10", "CARIM", 85, True),
    ("E10", "CARIM", "INT09", 38, True),

    ("E11", "INT09", "CCOM", 446.17, True),
    ("E12", "CCOM", "SOM", 123.14, True),
    ("E13", "SOM", "INT06", 116.59, True),

    ("E14", "INT09", "INT08", 201, True),
    ("E15", "INT08", "LIB", 38, True),
    ("E16", "INT08", "EBL", 136, True),
    ("E17", "EBL", "INT01", 67, True),

    ("E18", "INT01", "INT07", 373, True),
    ("E19", "INT01", "INT02", 126, True),
    ("E20", "INT02", "INT03", 86, True),
    ("E21", "INT03", "INT04", 321, True),
    ("E22", "INT03", "KAL", 25, True),
    ("E23", "INT04", "INT05", 138.46, True),

    # ADMIN circular road (assumed clockwise)
    ("E24", "INT07", "ADMIN", 12, False),
    ("E25", "ADMIN", "INT06", 17, False),
    ("E26", "INT06", "INT05", 13, False),
    ("E27", "INT05", "INT07", 23, False),
]




# CONSTRUCT THE GRAPH
def build_graph(node_data=None, edge_data=None):

    graph = Graph()
    errors = []

    # Use default datasets when none are provided
    if node_data is None:
        node_data = NODE_DATA

    if edge_data is None:
        edge_data = EDGE_DATA

    # Dynamically create nodes
    for record in node_data:
        try:
            node = Node(*record)
            graph.add_node(node)

        except (ValueError, TypeError) as error:
            errors.append(f"Node {record}: {error}")

    # Dynamically create edges
    for record in edge_data:
        try:
            edge = Edge(*record)
            graph.add_edge(edge)

        except (ValueError, TypeError) as error:
            errors.append(f"Edge {record}: {error}")

    return graph, errors
