import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. NETWORK DEFINITION
# ---------------------------------------------------------

# Road distances (g)
graph = {
    "MVLU College": {"Andheri": 4, "Jogeshwari": 3},
    "Andheri": {"Borivali": 15, "BKC": 10},
    "Jogeshwari": {"Borivali": 14},
    "Borivali": {"Thane": 20},
    "BKC": {"Thane": 18},
    "Thane": {"Panvel": 35},
    "Panvel": {"Khopoli": 40},
    "Khopoli": {"Lonavala": 18},
    "Lonavala": {"Bhushi Dam": 4},
    "Bhushi Dam": {}
}

# Heuristic values (h)
heuristics = {
    "MVLU College": 130,
    "Andheri": 120,
    "Jogeshwari": 118,
    "Borivali": 100,
    "BKC": 95,
    "Thane": 75,
    "Panvel": 45,
    "Khopoli": 18,
    "Lonavala": 4,
    "Bhushi Dam": 0
}

# Coordinates for drawing
coords = {
    "MVLU College": (0, 10),
    "Andheri": (-2, 8),
    "Jogeshwari": (2, 8),
    "Borivali": (0, 6),
    "BKC": (-2, 5),
    "Thane": (0, 4),
    "Panvel": (2, 2),
    "Khopoli": (4, 0),
    "Lonavala": (6, -2),
    "Bhushi Dam": (8, -4)
}

# ---------------------------------------------------------
# 2. RBFS ALGORITHM
# ---------------------------------------------------------

def rbfs_search(start, goal):
    success, path, cost, _ = rbfs(
        start,
        goal,
        g=0,
        f_limit=float("inf"),
        path=[start]
    )
    return path, cost

def rbfs(node, goal, g, f_limit, path):
    if node == goal:
        return True, path, g, g

    neighbours = graph[node]
    if not neighbours:
        return False, [], 0, float("inf")

    successors = []
    for neighbour, distance in neighbours.items():
        if neighbour not in path:
            new_g = g + distance
            new_f = max(new_g + heuristics[neighbour], g + heuristics[node])
            successors.append([new_f, neighbour, new_g])

    if not successors:
        return False, [], 0, float("inf")

    while True:
        successors.sort(key=lambda x: x[0])
        best = successors[0]

        if best[0] > f_limit:
            return False, [], 0, best[0]

        alternative = successors[1][0] if len(successors) > 1 else float("inf")

        success, result_path, total_cost, returned_f = rbfs(
            best[1],
            goal,
            best[2],
            min(f_limit, alternative),
            path + [best[1]]
        )

        best[0] = returned_f
        if success:
            return True, result_path, total_cost, returned_f

# ---------------------------------------------------------
# 3. RUN RBFS
# ---------------------------------------------------------

start = "MVLU College"
goal = "Bhushi Dam"

path, total_dist = rbfs_search(start, goal)

print("=" * 70)
print("             RECURSIVE BEST-FIRST SEARCH (RBFS)")
print("=" * 70)
print("Start :", start)
print("Goal  :", goal)
print()
print("Optimal Path:")
print(" -> ".join(path))
print()
print("Total Distance:", total_dist, "km")
print("\nPath Details")
print("-" * 70)
print("{:<5} {:<20} {:<12}".format("No.", "Location", "Heuristic"))
print("-" * 70)

for i, node in enumerate(path, start=1):
    print("{:<5} {:<20} {:<12}".format(i, node, heuristics[node]))
print("-" * 70)

# ---------------------------------------------------------
# 4. DRAW GRAPH
# ---------------------------------------------------------

plt.figure(figsize=(12, 8))
for node, neighbours in graph.items():
    x1, y1 = coords[node]
    for neighbour, dist in neighbours.items():
        x2, y2 = coords[neighbour]
        is_path = (
            node in path and
            neighbour in path and
            path.index(neighbour) == path.index(node) + 1
        )
        color = "red" if is_path else "gray"
        width = 4 if is_path else 2
        plt.plot([x1, x2], [y1, y2], color=color, linewidth=width)
        plt.text((x1 + x2) / 2, (y1 + y2) / 2, str(dist) + " km", color="blue", fontsize=9)

for node, (x, y) in coords.items():
    color = "orange" if node in path else "skyblue"
    plt.scatter(x, y, s=1800, color=color, edgecolors="black")
    plt.text(x, y, f"{node}\nh={heuristics[node]}", ha="center", va="center", fontsize=8, fontweight="bold")

plt.title("Recursive Best-First Search (RBFS)\nMVLU College → Bhushi Dam (Lonavala)", fontsize=14, fontweight="bold")
plt.axis("off")
plt.tight_layout()
plt.show()
