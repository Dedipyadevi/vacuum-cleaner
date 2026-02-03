from collections import deque

# Graph representation
graph = {
    'A': ['B', 'C', 'D'],
    'B': ['E', 'F'],
    'C': [],
    'D': ['I'],
    'E': ['G', 'H'],
    'F': [],
    'I': ['K', 'L'],
    'G': [],
    'H': [],
    'K': [],
    'L': []
}

def bfs(graph, start, goal):
    queue = deque([start])
    visited = []
    parent = {start: None}
    all_nodes = list(graph.keys())

    # Source node, vertices, edges
    print("Source Node:", start)
    print("Vertices (V):", all_nodes)

    all_edges = []
    for u in graph:
        for v in graph[u]:
            all_edges.append((u, v))
    print("Edges (E):", all_edges)

    step = 1
    while queue:
        current = queue.popleft()

        if current not in visited:
            visited.append(current)

        unvisited = [node for node in all_nodes if node not in visited]

        # Step-by-step BFS info
        print(f"\nStep {step}: Visiting Node {current}")
        print("Visited Nodes:", visited)
        print("Unvisited Nodes:", unvisited if unvisited else 0)

        children = graph[current]
        print("Child Vertices:", children)
        edges = [(current, child) for child in children]
        print("Edges from current node:", edges)

        # Add children to queue
        for child in children:
            if child not in visited and child not in queue:
                parent[child] = current
                queue.append(child)

        step += 1

        # Stop if goal reached
        if current == goal:
            break

    # Construct BFS path from start to goal
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()

    # Final Output
    print("\n-------------------------")
    print("Final Visited Nodes (BFS Order):", visited)
    print("Non-Visited Nodes:", 0 if not [node for node in all_nodes if node not in visited] else [node for node in all_nodes if node not in visited])
    print("Path of A:", " → ".join(path))

# Ask user for input
start_node = input("Enter source node: ").strip().upper()
goal_node = input("Enter goal node: ").strip().upper()

# Run BFS
bfs(graph, start_node, goal_node)
