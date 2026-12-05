
import folium


def create_route_map(
    nodes,
    path_coords=None,
    mst_edges=None,
    origin=None,
    destination=None
):

    # --- MAP CENTER ---
    if nodes and origin in nodes:
        center_coords = list(nodes[origin])

    elif nodes:
        center_coords = list(next(iter(nodes.values())))

    else:
        center_coords = [7.0846, 125.4836]

    # --- CREATE MAP ---
    m = folium.Map(
        location=center_coords,
        zoom_start=16,
        tiles="OpenStreetMap"
    )

    # --- PLOT BUILDINGS AND INTERSECTIONS ---
    for name, coords in nodes.items():

        if name == origin:
            color = "#16a34a"
            radius = 10
            label = f"START: {name}"

        elif name == destination:
            color = "#dc2626"
            radius = 10
            label = f"END: {name}"

        else:
            color = "#2563eb"
            radius = 7
            label = name

        folium.CircleMarker(
            location=coords,
            radius=radius,
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.9,
            tooltip=label,
            popup=(
                f"<b>{label}</b><br>"
                f"Lat: {coords[0]:.6f}<br>"
                f"Lon: {coords[1]:.6f}"
            )
        ).add_to(m)

    # --- DRAW DIJKSTRA SHORTEST PATH ---
    if path_coords and len(path_coords) > 1:

        folium.PolyLine(
            locations=path_coords,
            color="#ef4444",
            weight=5,
            opacity=0.9,
            tooltip="Shortest Path (Dijkstra)"
        ).add_to(m)

    # --- DRAW CAMPUS ROADS / MST ---
    if mst_edges:

        for road_coords in mst_edges:

            if len(road_coords) < 2:
                continue

            folium.PolyLine(
                locations=road_coords,
                color="#10b981",
                weight=4,
                dash_array="6, 6",
                opacity=0.85,
                tooltip="Campus Road Connection"
            ).add_to(m)

    # --- AUTOMATICALLY FIT MAP BOUNDARIES ---
    if path_coords:

        bounds = list(path_coords)

        if origin in nodes:
            bounds.append(nodes[origin])

        if destination in nodes:
            bounds.append(nodes[destination])

        m.fit_bounds(bounds, padding=(30, 30))

    elif nodes:

        m.fit_bounds(
            list(nodes.values()),
            padding=(30, 30)
        )

    return m
