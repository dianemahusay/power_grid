
# UP Mindanao Public Transportation Route Guide

A campus transportation route guide developed as a final project for CMSC 122 – Data Structures and Applications.

The system models the road network within the University of the Philippines Mindanao campus using a weighted graph. It helps users identify routes between campus buildings and intersections by calculating the shortest-distance path.

## Project Overview

The UP Mindanao Public Transportation Route Guide is designed to help students, faculty, staff, and visitors navigate the campus road network.

The application represents campus buildings and road intersections as vertices (nodes), while the roads connecting them are represented as weighted edges. Each edge has a distance measured in meters.

The system uses graph algorithms and data structures to provide route navigation, network analysis, and transportation location lookup.

## Features

- **Campus Network Visualization** – Displays the transportation network and its connected locations.
- **Shortest-Distance Route** – Finds the shortest-distance route between two selected locations using Dijkstra's Algorithm.
- **Minimum Spanning Tree** – Generates a minimum spanning tree using Kruskal's Algorithm.
- **Location Search** – Allows users to search for campus buildings and intersections.
- **Distance Calculation** – Displays the total distance of the selected route in meters.
- **One-Way Road Support** – Recognizes directional restrictions in designated campus road segments.

## Data Structures and Algorithms

The project implements the following data structures and algorithms:

### 1. Graph (Adjacency List)
Represents the UP Mindanao campus road network.

- Nodes represent buildings and road intersections.
- Edges represent road connections.
- Edge weights represent distances in meters.
- Supports bidirectional and one-way connections.

### 2. Dijkstra's Algorithm
Calculates the shortest-distance route between a selected starting point and destination.

### 3. Kruskal's Algorithm
Generates a minimum spanning tree using an undirected representation of the road network.

### 4. Custom Hash Table
Stores and retrieves information about campus locations. The implementation includes a custom hash function and collision handling.

## Technologies Used

- Python
- Streamlit
- Folium
- streamlit-folium

## Project Structure

```text
transpo_route/
│
├── app.py
├── visualization.py
│
├── graph.py
├── dataset.py
│
├── dijkstra.py
├── mst.py
├── hash_table.py
│
├── tests/
│   ├── test_graph.py
│   ├── test_dijkstra.py
│   ├── test_mst.py
│   └── test_hashTable.py
│
├── README.md
└── requirements.txt
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- pip (Python package installer)

### 1. Clone the Repository

```bash
git clone <repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd transpo_route
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## Testing

To run the project's tests:

```bash
python -m unittest discover -s tests
```

Make sure the graph, shortest-path algorithm, minimum spanning tree, and hash table are tested independently.

## Project Limitations

- The system focuses on the road network within the UP Mindanao campus.
- Edge weights represent road distances in meters, not estimated travel times.
- Route calculations depend on the accuracy of the provided campus network data.
- The MST is a theoretical minimum-distance connected network and does not necessarily represent a fully navigable route in both directions.

## Developers

**CMSC 122 – Data Structures and Applications**

Group Members:

1. Micarandayo, Sybil
2. Jaca, Mary Gwyneth Grace
3. Arroyo, Natasha Christine
4. Travero, Princess Dianne
5. Catacutan, Rhea Grace
6. Mahusay, Diane

**Institution:** University of the Philippines Mindanao

**Project:** Public Transportation Route Guide

**Academic Year:** 2026
