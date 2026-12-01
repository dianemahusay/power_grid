import math
from collections import deque


class Node:

    def __init__(self, node_id, name, abbreviation,
                 operating_hours, power_demand, label=None):

        self.id = node_id
        self.name = name
        self.abbreviation = abbreviation
        self.label = label

        self.operating_hours = operating_hours
        self.power_demand = power_demand

        self.daily_energy = operating_hours * power_demand



class Edge:

    def __init__(self, edge_id, source, destination,
                 distance, cost_per_meter):

        # Validate distance
        if not math.isfinite(distance) or distance <= 0:
            raise ValueError("Distance must be positive and finite.")

        # Validate installation rate
        if not math.isfinite(cost_per_meter) or cost_per_meter <= 0:
            raise ValueError("Cost per meter must be positive and finite.")

        self.id = edge_id
        self.source = source
        self.destination = destination
        self.distance = distance
        self.cost_per_meter = cost_per_meter

        # Calculate estimated installation cost
        self.cost = distance * cost_per_meter

        if not math.isfinite(self.cost) or self.cost <= 0:
            raise ValueError("Installation cost must be positive and finite.")

        # Installation cost serves as the edge weight
        self.weight = self.cost


# GRAPH DATA STRUCTURE
class Graph:

    def __init__(self):

        self.nodes = {}
        self.edges = []
        self.adjacency_list = {}


    # ADD NODE
    def add_node(self, node):

        if self.node_exists(node.abbreviation):
            raise ValueError("Node already exists.")

        if any(n.id == node.id for n in self.nodes.values()):
            raise ValueError("Node ID already exists.")

        self.nodes[node.abbreviation] = node
        self.adjacency_list[node.abbreviation] = {}


    # ADD UNDIRECTED WEIGHTED EDGE
    def add_edge(self, edge):

        source = edge.source
        destination = edge.destination

        if not self.node_exists(source):
            raise ValueError(f"Unknown node: {source}")

        if not self.node_exists(destination):
            raise ValueError(f"Unknown node: {destination}")

        if source == destination:
            raise ValueError("Self-loops are not allowed.")

        if not math.isfinite(edge.distance) or edge.distance <= 0:
            raise ValueError("Distance must be positive and finite.")

        if not math.isfinite(edge.weight) or edge.weight <= 0:
            raise ValueError("Edge weight must be positive and finite.")

        if self.edge_exists(source, destination):
            raise ValueError("Duplicate edge.")

        if any(e.id == edge.id for e in self.edges):
            raise ValueError("Edge ID already exists.")

        # Store the edge only once
        self.edges.append(edge)

        # Store both directions in the adjacency list
        self.adjacency_list[source][destination] = edge.weight
        self.adjacency_list[destination][source] = edge.weight


    # CHECK WHETHER A NODE EXISTS
    def node_exists(self, abbreviation):

        return abbreviation in self.nodes


    # CHECK WHETHER AN EDGE EXISTS
    def edge_exists(self, source, destination):

        return destination in self.adjacency_list.get(source, {})


    # RETRIEVE A NODE
    def get_node(self, abbreviation):

        return self.nodes.get(abbreviation)


    # RETRIEVE NEIGHBORING NODES
    def get_neighbors(self, abbreviation):

        if not self.node_exists(abbreviation):
            raise ValueError("Node does not exist.")

        return list(self.adjacency_list[abbreviation].items())


    # RETRIEVE EDGE WEIGHT
    def get_edge_weight(self, source, destination):

        return self.adjacency_list.get(source, {}).get(
            destination, float("inf")
        )


    # RETRIEVE ALL NODES
    def get_all_nodes(self):

        return list(self.nodes.values())


    # RETRIEVE ALL EDGES
    def get_all_edges(self):

        return list(self.edges)


    # RETRIEVE NODE COUNT
    def get_node_count(self):

        return len(self.nodes)


    # RETRIEVE EDGE COUNT
    def get_edge_count(self):

        return len(self.edges)


    # CHECK CONNECTIVITY USING BFS
    def is_connected(self):

        if not self.nodes:
            return False

        start = next(iter(self.nodes))

        visited = {start}
        queue = deque([start])

        while queue:

            current = queue.popleft()

            for neighbor in self.adjacency_list[current]:

                if neighbor not in visited:

                    visited.add(neighbor)
                    queue.append(neighbor)

        return len(visited) == len(self.nodes)


    # RETRIEVE ISOLATED NODES
    def get_isolated_nodes(self):

        return [
            node for node in self.nodes
            if not self.adjacency_list[node]
        ]


    # VALIDATE PROJECT REQUIREMENTS
    def validate_graph(self):

        return (
            self.get_edge_count() >= 20
            and self.is_connected()
        )


    # DISPLAY GRAPH INFORMATION
    def display_graph(self):

        print("\n===== GRAPH INFORMATION =====")
        print("Total nodes:", self.get_node_count())
        print("Total edges:", self.get_edge_count())
        print("Connected:", self.is_connected())
        print("Isolated nodes:", self.get_isolated_nodes())
        print("Valid graph:", self.validate_graph())
