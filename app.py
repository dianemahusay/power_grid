import math
from dataset import build_graph


def main():

    print("========== POWER GRID PLANNER ==========")

    # Input installation cost per meter
    while True:
        try:
            cost_per_meter = float(
                input("Enter installation cost per meter (PHP): ")
            )

            # Validate the input
            if not math.isfinite(cost_per_meter) or cost_per_meter <= 0:
                print("Installation cost must be a positive, finite number.")
                continue

            break

        except ValueError:
            print("Invalid input. Please enter a numerical value.")

    # Construct the graph using the user-defined installation rate
    graph, errors = build_graph(cost_per_meter)

    print(f"\nInstallation Rate: PHP {cost_per_meter:,.2f}/meter")

    # Display node dataset
    print("\n================ NODE DATASET ================")

    print(
        f"{'ID':<5}"
        f"{'LABEL':<8}"
        f"{'NAME':<30}"
        f"{'ABBR':<10}"
        f"{'HOURS/DAY':>12}"
        f"{'POWER (kW)':>15}"
        f"{'ENERGY (kWh/day)':>20}"
    )

    for node in graph.get_all_nodes():

        print(
            f"{node.id:<5}"
            f"{node.label or '-':<8}"
            f"{node.name:<35}"
            f"{node.abbreviation:<10}"
            f"{node.operating_hours:>12}"
            f"{node.power_demand:>15.2f}"
            f"{node.daily_energy:>20.2f}"
        )

    # Display edge dataset
    print("\n================ EDGE DATASET ================")

    print(
        f"{'ID':<6}"
        f"{'SOURCE':<12}"
        f"{'DESTINATION':<15}"
        f"{'DISTANCE (m)':>15}"
        f"{'COST (PHP)':>18}"
    )

    for edge in graph.get_all_edges():

        print(
            f"{edge.id:<6}"
            f"{edge.source:<12}"
            f"{edge.destination:<15}"
            f"{edge.distance:>15,.2f}"
            f"{edge.cost:>18,.2f}"
        )

    # Display rejected edge records
    if errors:

        print("\n===== DATASET ERRORS =====")

        for error in errors:
            print(error)

    # Display graph validation results
    graph.display_graph()

    # Check project requirements
    print("\n===== PROJECT REQUIREMENTS =====")

    print(
        "Minimum 20 edges:",
        "PASSED" if graph.get_edge_count() >= 20
        else "FAILED"
    )

    print(
        "Connected graph:",
        "PASSED" if graph.is_connected()
        else "FAILED"
    )

    print(
        "Dataset validation:",
        "PASSED" if graph.validate_graph() and not errors
        else "FAILED"
    )


if __name__ == "__main__":

    main()