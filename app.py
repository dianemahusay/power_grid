# Optional: import your algorithm functions once ready
# from dijkstra import dijkstra
# from mst import prim_mst
import streamlit as st
from streamlit_folium import st_folium

from dataset import (
    build_graph,
    NODE_DATA,
    UPMIN_COORDS,
    ROAD_GEOMETRY,
    BUILDING_ACCESS
)
from visualization import create_route_map
from dijkstra import dijkstra

# from mst import prim_mst

st.set_page_config(
    page_title="UPMin Campus Transportation Guide",
    page_icon="🎓",
    layout="wide",
)


# RETRIEVE ROAD GEOMETRY
def get_road_coordinates(edge, source, destination):

    intermediate = ROAD_GEOMETRY.get(edge.id, [])

    # Reverse geometry if traveling in the opposite direction
    if source == edge.destination:
        intermediate = list(reversed(intermediate))

    return [
        UPMIN_COORDS[source],
        *intermediate,
        UPMIN_COORDS[destination]
    ]


def main():

    # --- GRAPH INITIALIZATION ---
    graph, errors = build_graph()

    all_nodes = graph.get_all_nodes()
    all_edges = graph.get_all_edges()

   # Retrieve building names and abbreviations from NODE_DATA
    buildings = {
        abbreviation: name
        for node_id, name, abbreviation, node_type in NODE_DATA
        if node_type == "Building"
    }

    # Map all nodes, including intersections
    map_nodes = {
        f"{n.name} ({n.abbreviation})":
            UPMIN_COORDS[n.abbreviation]
        for n in all_nodes
        if n.abbreviation in UPMIN_COORDS
    }

    # --- HEADER ---
    st.title("🎓 UPMin Campus Transportation Guide")

    if errors:
        for error in errors:
            st.error(error)
        st.stop()

    source = None
    destination = None

    origin_label = None
    dest_label = None

    path_coords = None
    mst_edges = None

    # --- SIDEBAR CONTROLS ---
    
    # --- SIDEBAR CONTROLS ---
    with st.sidebar:

        st.header("Route Settings")

        mode = st.radio(
            "View Mode",
            [
                "Shortest Path (Dijkstra)",
                "Campus Network (MST)",
                "All Campus Roads"
            ],
        )

        # Building selection for Dijkstra
        if mode == "Shortest Path (Dijkstra)":

            options = list(buildings.keys())

            source = st.selectbox(
                "Origin Building",
                options,
                format_func=lambda key: buildings[key],
                index=0
            )

            destination = st.selectbox(
                "Destination Building",
                options,
                format_func=lambda key: buildings[key],
                index=min(1, len(options) - 1)
            )

            # Generate labels for map visualization
            origin_label = f"{buildings[source]} ({source})"
            dest_label = f"{buildings[destination]} ({destination})"

        # --- GRAPH INFORMATION ---
        st.divider()
        st.subheader("Graph Information")

        st.write(f"**Total nodes:** {graph.get_node_count()}")
        st.write(f"**Total edges:** {graph.get_edge_count()}")
        st.write(f"**Strongly connected:** {graph.is_connected()}")
        st.write(f"**Valid graph:** {graph.validate_graph()}")

        isolated = graph.get_isolated_nodes()

        st.write(
            f"**Isolated nodes:** "
            f"{isolated if isolated else 'None'}"
        )


    # --- PREPARE MAP EDGES / PATHS ---
    if mode == "All Campus Roads":

        # Display all road connections with their geometry
        mst_edges = [
            get_road_coordinates(
                edge,
                edge.source,
                edge.destination
            )
            for edge in all_edges
            if edge.source in UPMIN_COORDS
            and edge.destination in UPMIN_COORDS
        ]

    elif mode == "Shortest Path (Dijkstra)":

        # Retrieve designated access intersections
        origin_intersection = BUILDING_ACCESS.get(source)
        dest_intersection = BUILDING_ACCESS.get(destination)

        # Validate selected buildings
        if source == destination:

            st.warning(
                "Please select different origin "
                "and destination buildings."
            )

        # Check if access intersections are assigned
        elif not origin_intersection or not dest_intersection:

            st.warning(
                "The selected building has no "
                "designated access intersection."
            )

        # Check if intersections exist in the graph
        elif (
            not graph.node_exists(origin_intersection)
            or not graph.node_exists(dest_intersection)
        ):

            st.error(
                "The designated access intersection "
                "does not exist in the graph."
            )

        else:

            # Execute Dijkstra's algorithm
            path, total_distance = dijkstra(
                graph,
                origin_intersection,
                dest_intersection
            )

            if path:

                # Initialize route coordinates
                path_coords = [
                    UPMIN_COORDS[path[0]]
                ]

                # Traverse consecutive nodes in the shortest path
                for road_source, road_destination in zip(
                    path, path[1:]
                ):

                    matched_edge = None

                    # Find the corresponding road connection
                    for edge in all_edges:

                        # Forward direction
                        forward = (
                            edge.source == road_source
                            and edge.destination == road_destination
                        )

                        # Reverse direction for two-way roads
                        reverse = (
                            edge.bidirectional
                            and edge.source == road_destination
                            and edge.destination == road_source
                        )

                        if forward or reverse:

                            matched_edge = edge
                            break

                    # Validate road connection
                    if matched_edge is None:

                        st.error(
                            f"Invalid road connection: "
                            f"{road_source} to {road_destination}"
                        )

                        path_coords = None
                        break

                    # Retrieve road geometry
                    segment = get_road_coordinates(
                        matched_edge,
                        road_source,
                        road_destination
                    )

                    # Append coordinates without duplicate endpoints
                    path_coords.extend(segment[1:])

                # Display shortest path information
                if path_coords is not None:

                    with st.sidebar:

                        st.divider()
                        st.subheader("Shortest Path")

                        st.write(
                            f"**Origin Building:** "
                            f"{buildings[source]}"
                        )

                        st.write(
                            f"**Destination Building:** "
                            f"{buildings[destination]}"
                        )

                        st.write(
                            f"**Origin Access:** "
                            f"{origin_intersection}"
                        )

                        st.write(
                            f"**Destination Access:** "
                            f"{dest_intersection}"
                        )

                        st.write(
                            f"**Total Road Distance:** "
                            f"{total_distance:.2f} m"
                        )

                        st.write(" → ".join(path))

            else:

                st.warning("No available route found.")

    elif mode == "Campus Network (MST)":

        # Integrate MST algorithm here
        st.info("MST algorithm is not yet integrated.")

    # --- MAP VISUALIZATION ---
    route_map = create_route_map(
        nodes=map_nodes,
        path_coords=path_coords,
        mst_edges=mst_edges,
        origin=origin_label,
        destination=dest_label
    )

    st_folium(
        route_map,
        width=950,
        height=550,
        returned_objects=[]
    )



if __name__ == "__main__":
    main()
