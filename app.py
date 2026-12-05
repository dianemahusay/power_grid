import streamlit as st
from streamlit_folium import st_folium
from dataset import build_graph
from visualization import create_route_map
# Optional: import your algorithm functions once ready
# from dijkstra import dijkstra
# from mst import prim_mst

st.set_page_config(
    page_title="UPMin Campus Transportation Guide",
    page_icon="🎓",
    layout="wide",
)

# UPMin Campus coordinates mapped to your dataset.py abbreviations
UPMIN_COORDS = {
    # --- BUILDINGS (Matched to OpenStreetMap labels in your screenshot) ---
    "ADMIN": (7.0857, 125.4849),  # CHSS Admin Building (west of Oblation Circle)
    "SOM": (7.0870, 125.4841),  # School of Management (north, University Ave)
    "LIB": (7.0848, 125.4838),  # UP Mindanao Library (west-center)
    "EBL": (
        7.0840,
        125.4852,
    ),  # Elias B. Lopez Dormitory Hall (south of Bagobo Rd)
    "KAL": (
        7.0849,
        125.4867,
    ),  # Kalimudan Covered Court (east, past Student Center Lane)
    "CSM": (7.0836, 125.4773),  # College of Science & Math (further west)
    "CARIM": (7.0845, 125.4793),  # Between CSM and University Ave / SOM
    "CCOM": (7.0867, 125.4813),  # Cultural Complex (east of SOM along Univ Ave)
    "SCOM": (7.0864, 125.4717),  # Sports Complex / DHK (northwest campus)
    # --- INTERSECTIONS (Snapped to the actual roads between those buildings) ---
    "INT01": (7.0842, 125.4857),  # Bagobo Road north of EBL Dormitory
    "INT02": (7.0842, 125.4866),  # Bagobo Rd & road heading south from Oblation
    "INT03": (7.0849, 125.4866),  # Bagobo Rd & Student Center Lane (by Kalimudan)
    "INT04": (7.0862, 125.4868),  # Student Center Lane & University Ave (east)
    "INT05": (7.0859, 125.4856),  # South-east side of Oblation Circle
    "INT06": (7.0861, 125.4852),  # North-east side of Oblation Circle
    "INT07": (7.0855, 125.4854),  # West side of Oblation Circle (by ADMIN)
    "INT08": (7.0843, 125.4839),  # Bagobo Rd south of Library
    "INT09": (7.0844, 125.4801),  # University Ave south of SOM
    "INT10": (7.0844, 125.4777),  # University Ave junction south of CSM
    "INT11": (7.0846, 125.4723),  # Road heading north toward Sports Complex
    "INT12": (7.0870, 125.4721),  # East side of Sports Complex loop
    "INT13": (7.0870, 125.4694),  # Northeast corner of Sports Complex loop
    "INT14": (7.0848, 125.4694),  # Northwest corner of Sports Complex loop
    "INT15": (7.0863, 125.4721),  # South entrance to Sports Complex / DHK
}

def main():
  # --- YOUR ORIGINAL GRAPH INITIALIZATION ---
  graph, errors = build_graph()
  all_nodes = graph.get_all_nodes()
  all_edges = graph.get_all_edges()

  # Filter buildings for user dropdowns (while keeping intersections on the graph)
  buildings = [n for n in all_nodes if n.node_type == "Building"]
  building_labels = {f"{n.name} ({n.abbreviation})": n for n in buildings}

  # Map all node abbreviations -> (lat, lon) for Folium
  map_nodes = {
      f"{n.name} ({n.abbreviation})": UPMIN_COORDS[n.abbreviation]
      for n in all_nodes
      if n.abbreviation in UPMIN_COORDS
  }

  # --- HEADER ---
  st.title("🎓 UPMin Campus Transportation Guide")
  if errors:
    for error in errors:
      st.error(error)

  # --- SIDEBAR CONTROLS ---
  with st.sidebar:
    st.header("Route Settings")
    mode = st.radio(
        "View Mode",
        ["Shortest Path (Dijkstra)", "Campus Network (MST)", "All Campus Roads"],
    )

    origin_label = None
    dest_label = None

    if mode == "Shortest Path (Dijkstra)":
      options = list(building_labels.keys())
      origin_label = st.selectbox("Origin Building", options, index=0)
      dest_label = st.selectbox(
          "Destination Building", options, index=min(1, len(options) - 1)
      )

    st.divider()
    st.subheader("Graph Information")
    st.write(f"**Total nodes:** {graph.get_node_count()}")
    st.write(f"**Total edges:** {graph.get_edge_count()}")
    st.write(f"**Strongly connected:** {graph.is_connected()}")
    st.write(f"**Valid graph:** {graph.validate_graph()}")
    isolated = graph.get_isolated_nodes()
    st.write(f"**Isolated nodes:** {isolated if isolated else 'None'}")

  # --- PREPARE MAP EDGES / PATHS ---
  path_coords = None
  mst_edges = None

  if mode == "All Campus Roads":
    # Draws every road from your EDGE_DATA
    mst_edges = [
        (UPMIN_COORDS[e.source], UPMIN_COORDS[e.destination])
        for e in all_edges
        if e.source in UPMIN_COORDS and e.destination in UPMIN_COORDS
    ]
  elif mode == "Shortest Path (Dijkstra)" and origin_label and dest_label:
    # Connect your dijkstra.py function here:
    # path_abbrs, total_dist = dijkstra(graph, building_labels[origin_label].abbreviation, building_labels[dest_label].abbreviation)
    # path_coords = [UPMIN_COORDS[abbr] for abbr in path_abbrs]
    path_coords = [map_nodes[origin_label], map_nodes[dest_label]]

  # --- TABS: MAP VIEW & YOUR ORIGINAL DATASET TABLES ---
  tab_map, tab_data = st.tabs(["🗺️ Interactive Campus Map", "📋 Node & Edge Dataset"])

  with tab_map:
    route_map = create_route_map(
        nodes=map_nodes,
        path_coords=path_coords,
        mst_edges=mst_edges,
        origin=origin_label,
        destination=dest_label,
    )
    st_folium(route_map, width=950, height=550, returned_objects=[])

  with tab_data:
    col1, col2 = st.columns(2)
    with col1:
      st.subheader("Node Dataset")
      st.dataframe(
          [
              {
                  "ID": n.id,
                  "Name": n.name,
                  "Abbr": n.abbreviation,
                  "Type": n.node_type,
              }
              for n in all_nodes
          ],
          use_container_width=True,
          hide_index=True,
      )
    with col2:
      st.subheader("Edge Dataset")
      st.dataframe(
          [
              {
                  "ID": e.id,
                  "Source": e.source,
                  "Destination": e.destination,
                  "Distance (m)": round(e.distance, 2),
                  "Direction": "Two-way" if e.bidirectional else "One-way",
              }
              for e in all_edges
          ],
          use_container_width=True,
          hide_index=True,
      )


if __name__ == "__main__":
  main()
  
