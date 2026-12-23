
# ==========================================
# DEPTH FIRST SEARCH (DFS)
# ==========================================

# Define the graph
graph = {
    'A': ['B', 'C', 'D'],
    'B': ['E', 'F'],
    'C': ['G'],
    'D': ['H'],
    'E': [],
    'F': [],
    'G': [],
    'H': []
}


# Get children of a node
def children(node):
    return graph.get(node, [])


# Display tree structure
def show_tree(node, prefix="", is_last=True):

    connector = "└── " if is_last else "├── "
    print(prefix + connector + node)

    child_nodes = children(node)

    for i, child in enumerate(child_nodes):

        new_prefix = prefix + (
            "    " if is_last else "│   "
        )

        show_tree(
            child,
            new_prefix,
            i == len(child_nodes) - 1
        )


# Depth First Search Algorithm
def DFS(node, goal, visited, path):

    # Mark current node as visited
    visited.add(node)
    path.append(node)

    print("Visiting:", node)

    # Check goal
    if node == goal:
        return True

    # Explore children recursively
    for child in children(node):

        if child not in visited:

            if DFS(child, goal, visited, path):
                return True

    # Backtracking
    path.pop()

    return False


# ==========================================
# MAIN PROGRAM
# ==========================================

start = 'A'
goal = 'G'

visited = set()
path = []

print("========== DFS SEARCH PROJECT ==========")

print("\nTree Structure:")
show_tree(start)

print("\nStart Node:", start)
print("Goal Node:", goal)

print("\n========== DFS SEARCH RESULT ==========")

result = DFS(start, goal, visited, path)

if result:
    print("\nGoal Found:", goal)
    print("Traversal Path:", " -> ".join(path))
else:
    print("\nGoal Not Found!")
    print("Visited Nodes:", " -> ".join(visited))
