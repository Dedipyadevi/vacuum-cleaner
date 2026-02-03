import heapq

# Weighted tree (from the given diagram)
graph = {
    'A': [('B', 2), ('C', 3), ('D', 4)],

    'B': [('E', 2), ('F', 3)],
    'C': [('H', 2)],
    'D': [('H', 4)],

    'E': [('I', 2)],
    'F': [('J', 3)],
    'H': [('K', 2), ('L', 4)],

    'I': [('N', 3)],
    'K': [('M', 2)],
    'L': [('O', 3)],

    'N': [('P', 2), ('Q', 3)],
    'O': [('R', 4)],

    'P': [('S', 2), ('T', 3)],
    'R': [('U', 2), ('V', 3)],

    'S': [('W', 2), ('X', 3)],
    'U': [('Y', 2)],
    'V': [('Z', 3)],

    # Leaf nodes
    'J': [], 'M': [], 'Q': [], 'T': [],
    'W': [], 'X': [], 'Y': [], 'Z': []
}

def uniform_cost_search(graph, start, goal):
    pq = [(0, start, None)]   # (cost, node, parent)
    visited = set()
    parent = {}

    while pq:
        cost, node, par = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)
        parent[node] = par

        print(f"Expanding: {node} | Cost: {cost}")

        # Stop when goal is selected for expansion
        if node == goal:
            break

        for child, edge_cost in graph[node]:
            if child not in visited:
                heapq.heappush(pq, (cost + edge_cost, child, node))

    # Construct optimal path
    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()

    print("\nOptimal Path:", " → ".join(path))
    print("Total Cost:", cost)


# -------- USER INPUT --------
start_node = input("Enter Initial Node: ").strip().upper()
goal_node = input("Enter Goal Node: ").strip().upper()

uniform_cost_search(graph, start_node, goal_node)
