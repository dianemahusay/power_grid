from dataset import build_graph

def main():

    graph, errors = build_graph()

    print("\n===== CAMPUS TRANSPORTATION GUIDE =====")

    print("\n===== NODE DATASET =====")

    print(
        f"{'ID':<5}"
        f"{'NAME':<35}"
        f"{'ABBR':<12}"
        f"{'TYPE':<15}"
    )

    for node in graph.get_all_nodes():

        print(
            f"{node.id:<5}"
            f"{node.name:<35}"
            f"{node.abbreviation:<12}"
            f"{node.node_type:<15}"
        )

    print("\n===== EDGE DATASET =====")

    print(
        f"{'ID':<8}"
        f"{'SOURCE':<12}"
        f"{'DESTINATION':<15}"
        f"{'DISTANCE (m)':>15}"
        f"{'DIRECTION':>15}"
    )

    for edge in graph.get_all_edges():

        direction = (
            "Two-way" if edge.bidirectional
            else "One-way"
        )

        print(
            f"{edge.id:<8}"
            f"{edge.source:<12}"
            f"{edge.destination:<15}"
            f"{edge.distance:>15.2f}"
            f"{direction:>15}"
        )

    print("\n===== GRAPH INFORMATION =====")

    print("Total nodes:", graph.get_node_count())
    print("Total edges:", graph.get_edge_count())
    print("Strongly connected:", graph.is_connected())
    print("Isolated nodes:", graph.get_isolated_nodes())
    print("Valid graph:", graph.validate_graph())

    if errors:
        print("\n===== ERRORS =====")

        for error in errors:
            print(error)


if __name__ == "__main__":
    main()
