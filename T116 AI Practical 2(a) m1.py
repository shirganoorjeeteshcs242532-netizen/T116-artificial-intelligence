import heapq
import matplotlib.pyplot as plt
import networkx as nx

# -------------------------------------------------------------------------
# 1. DATA STRUCTURE POPULATION
# -------------------------------------------------------------------------

graph = {
    'MVLU College': {'Bandra': 12, 'Sion': 14},
    'Bandra': {'Worli': 6, 'Byculla': 10},
    'Sion': {'Byculla': 13},
    'Worli': {'Byculla': 5, 'CSMT': 9},
    'Byculla': {'CSMT': 6},
    'CSMT': {'Marine Lines': 2},
    'Marine Lines': {}
}

heuristics = {
    'MVLU College': 20,
    'Bandra': 12,
    'Sion': 11,
    'Worli': 7,
    'Byculla': 5,
    'CSMT': 2,
    'Marine Lines': 0
}

node_positions = {
    'MVLU College': (2, 8),
    'Bandra': (1, 6),
    'Sion': (3, 6),
    'Worli': (1, 4),
    'Byculla': (3, 4),
    'CSMT': (2, 2),
    'Marine Lines': (2, 0)
}

# -------------------------------------------------------------------------
# 2. A* SEARCH ALGORITHM
# -------------------------------------------------------------------------

def a_star_search(graph, heuristics, start, goal):
    priority_queue = [(heuristics[start], start, [start], 0)]
    visited = set()

    while priority_queue:
        f_score, current, path, g_score = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            return path, g_score

        for neighbor, edge_weight in graph[current].items():
            if neighbor not in visited:
                next_g = g_score + edge_weight
                next_f = next_g + heuristics[neighbor]
                heapq.heappush(
                    priority_queue,
                    (next_f, neighbor, path + [neighbor], next_g)
                )

    return None, float('inf')

# -------------------------------------------------------------------------
# RUN THE ALGORITHM
# -------------------------------------------------------------------------

start = "MVLU College"
goal = "Marine Lines"

optimal_path, total_distance = a_star_search(
    graph,
    heuristics,
    start,
    goal
)

# -------------------------------------------------------------------------
# DISPLAY OUTPUT
# -------------------------------------------------------------------------

print("=" * 70)
print("                 A* SEARCH ALGORITHM")
print("=" * 70)

print(f"Start Node : {start}")
print(f"Goal Node  : {goal}")
print()

print("Optimal Path:")
print(" -> ".join(optimal_path))
print()

print(f"Total Distance : {total_distance} km")
print()

print("=" * 70)
print("{:<5} {:<20} {:<15}".format("No.", "Location", "Heuristic"))
print("=" * 70)

for i, node in enumerate(optimal_path, start=1):
    print("{:<5} {:<20} {:<15}".format(i, node, heuristics[node]))

print("=" * 70)

# -------------------------------------------------------------------------
# 3. GRAPH VISUALIZATION
# -------------------------------------------------------------------------

G = nx.DiGraph()

for node, neighbors in graph.items():
    for neighbor, weight in neighbors.items():
        G.add_edge(node, neighbor, weight=weight)

plt.figure(figsize=(10, 8))

path_edges = list(zip(optimal_path[:-1], optimal_path[1:]))
normal_edges = [edge for edge in G.edges() if edge not in path_edges]

nx.draw_networkx_nodes(
    G,
    node_positions,
    node_size=2500,
    node_color='lightblue'
)

nx.draw_networkx_edges(
    G,
    node_positions,
    edgelist=normal_edges,
    edge_color='gray',
    width=1.5,
    arrows=True,
    arrowsize=20
)

nx.draw_networkx_edges(
    G,
    node_positions,
    edgelist=path_edges,
    edge_color='darkorange',
    width=3.5,
    arrows=True,
    arrowsize=20
)

node_labels = {
    node: f"{node}\nh(n)={heuristics[node]}"
    for node in G.nodes()
}

nx.draw_networkx_labels(
    G,
    node_positions,
    labels=node_labels,
    font_size=9,
    font_weight='bold'
)

edge_labels = nx.get_edge_attributes(G, 'weight')

formatted_edge_labels = {
    edge: f"{weight} km"
    for edge, weight in edge_labels.items()
}

nx.draw_networkx_edge_labels(
    G,
    node_positions,
    edge_labels=formatted_edge_labels,
    font_color='red',
    font_size=8
)

plt.title(
    "A* Routing Map: MVLU College to Marine Lines\n"
    "Highlighted Orange Path = Optimal Route",
    fontsize=14
)

plt.axis("off")
plt.tight_layout()
plt.show()
