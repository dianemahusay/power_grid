import folium


def create_route_map(
    nodes, path_coords=None, mst_edges=None, origin=None, destination=None
):
  """
    Renders an interactive Folium map centered on UP Mindanao.
    - nodes: dict of { "Stop Name": (lat, lon) }
    - path_coords: list of (lat, lon) tuples for Dijkstra's shortest path
    - mst_edges: list of ((lat1, lon1), (lat2, lon2)) tuples for the MST
    """
  # Default center: UP Mindanao Campus, Mintal
  if nodes and origin in nodes:
    center_coords = list(nodes[origin])
  elif nodes:
    center_coords = list(next(iter(nodes.values())))
  else:
    center_coords = [7.0846, 125.4836]

  m = folium.Map(location=center_coords, zoom_start=16, tiles="OpenStreetMap")

  # 1. Plot all campus stops/landmarks
  for name, coords in nodes.items():
    if name == origin:
      color, radius = "#16a34a", 10  # Green: Origin
      label = f"START: {name}"
    elif name == destination:
      color, radius = "#dc2626", 10  # Red: Destination
      label = f"END: {name}"
    else:
      color, radius = "#2563eb", 7  # Blue: Campus Stop
      label = name

    folium.CircleMarker(
        location=coords,
        radius=radius,
        color=color,
        fill=True,
        fill_color=color,
        fill_opacity=0.9,
        tooltip=label,
        popup=f"<b>{label}</b><br>Lat: {coords[0]:.5f}<br>Lon: {coords[1]:.5f}",
    ).add_to(m)

  # 2. Draw Dijkstra Shortest Path (Solid Red Line)
  if path_coords and len(path_coords) > 1:
    folium.PolyLine(
        locations=path_coords,
        color="#ef4444",
        weight=5,
        opacity=0.9,
        tooltip="Shortest Path (Dijkstra)",
    ).add_to(m)

  # 3. Draw Minimum Spanning Tree (Dashed Green Lines)
  if mst_edges:
    for coord_a, coord_b in mst_edges:
      folium.PolyLine(
          locations=[coord_a, coord_b],
          color="#10b981",
          weight=4,
          dash_array="6, 6",
          opacity=0.85,
          tooltip="MST Connection",
      ).add_to(m)

  return m
