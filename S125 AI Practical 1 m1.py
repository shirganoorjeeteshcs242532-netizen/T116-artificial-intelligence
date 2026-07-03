from collections import deque

# Road map ko graph ki form me store kiya hai
graph = {
    "MVLU": ["Marol Naka", "Airport Road"],
    "Marol Naka": ["MVLU", "JB Nagar", "Chakala"],
    "JB Nagar": ["Marol Naka"],
    "Chakala": ["Marol Naka", "WEH Metro"],
    "WEH Metro": ["Chakala", "Vakola"],
    "Vakola": ["WEH Metro", "Bandra East"],
    "Bandra East": ["Vakola", "BKC"],
    "Airport Road": ["MVLU", "Kurla"],
    "Kurla": ["Airport Road", "BKC"],
    "BKC": ["Kurla", "Bandra East"]
}

def bfs(graph, start, goal):

    # Starting point ko queue me dala
    queue = deque([(start, [start])])

    # Visit hue nodes yaha store honge
    visited = set()

    # Jab tak queue me data hai
    while queue:

        # Queue se pehla node nikala
        node, path = queue.popleft()

        # Agar destination mil gaya to path return kar do
        if node == goal:
            return path

        # Agar pehle visit nahi hua
        if node not in visited:

            # Visit mark kar diya
            visited.add(node)

            # Uske neighbours queue me add kiye
            for neighbour in graph[node]:
                queue.append((neighbour, path + [neighbour]))

# Function call
path = bfs(graph, "MVLU", "BKC")

print("Shortest Route using BFS")
print(" -> ".join(path))




def dfs(graph, start, goal):

    # Starting point ko stack me dala
    stack = [(start, [start])]

    # Visit hue nodes store karne ke liye
    visited = set()

    # Jab tak stack empty na ho
    while stack:

        # Last wala node nikala
        node, path = stack.pop()

        # Destination mil gaya
        if node == goal:
            return path

        # Agar visit nahi hua
        if node not in visited:

            # Visit mark kiya
            visited.add(node)

            # Neighbours stack me add kiye
            for neighbour in reversed(graph[node]):
                stack.append((neighbour, path + [neighbour]))

# Function call
path = dfs(graph, "MVLU", "BKC")

print("Route using DFS")
print(" -> ".join(path))
