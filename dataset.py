import math
from graph import Node, Edge, Graph



# ID, Name, Abbreviation, Operating Hours, Power Demand
NODE_DATA = [
    (0, "CSM", "CSM", 24, 120, "A"),
    (1, "Administration Building/CHSS", "ADMIN", 24, 100, "B"),
    (2, "SOM", "SOM", 12, 60, "C"),
    (3, "EBL", "EBL", 24, 30, "D"),
    (4, "Karim", "KARIM", 12, 40, "E"),
    (5, "Cultural Complex", "CCOM", 10, 30, "F"),
    (6, "Sports Complex", "SCOM", 12, 80, "G"),
    (7, "Library", "LIB", 12, 75, "H")
]


# Edge ID, Source, Destination, Distance (meters)
EDGE_DATA = [
    ("E01", "POWER", "ADMIN", 100),
    ("E02", "POWER", "CSM", 200),
    ("E03", "POWER", "SCOM", 300),
    ("E04", "POWER", "EBL", 150),
    ("E05", "CSM", "SCOM", 320),
    ("E06", "CSM", "KARIM", 120),
    ("E07", "CSM", "EBL", 600),
    ("E08", "CSM", "LIB", 210),
    ("E09", "ADMIN", "SOM", 310),
    ("E10", "ADMIN", "LIB", 270),
    ("E11", "ADMIN", "CCOM", 400),
    ("E12", "ADMIN", "CSM", 900),
    ("E13", "ADMIN", "SCOM", 500),
    ("E14", "SOM", "CCOM", 40),
    ("E15", "SOM", "KARIM", 145),
    ("E16", "SOM", "LIB", 350),
    ("E17", "EBL", "KARIM", 230),
    ("E18", "EBL", "LIB", 75),
    ("E19", "EBL", "CCOM", 290),
    ("E20", "EBL", "SOM", 440)
]


# CONSTRUCT THE GRAPH
def build_graph(cost_per_meter, edge_data=None):

    graph = Graph()
    errors = []

    # Validate installation cost per meter
    if not math.isfinite(cost_per_meter) or cost_per_meter <= 0:
        raise ValueError("Cost per meter must be positive and finite.")

    # Add all building nodes
    for record in NODE_DATA:
        graph.add_node(Node(*record))

    # Calculate total daily energy consumption
    total_energy = sum(
        node.daily_energy
        for node in graph.get_all_nodes()
    )

    # Calculate equivalent average power supply
    average_supply = total_energy / 24

    # Add the hypothetical transformer node
    transformer = Node(
        8,
        "Transformer",
        "POWER",
        24,
        average_supply
    )

    graph.add_node(transformer)

    # Use the predefined edge dataset
    if edge_data is None:
        edge_data = EDGE_DATA

    # Add weighted edges
    for record in edge_data:

        try:
            edge = Edge(*record, cost_per_meter)
            graph.add_edge(edge)

        except (ValueError, TypeError) as error:
            errors.append(f"{record}: {error}")

    return graph, errors