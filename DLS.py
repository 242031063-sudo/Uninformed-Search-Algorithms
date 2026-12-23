
# ==========================================
# DEPTH LIMITED SEARCH (DLS)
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


# Depth Limited Search Algorithm
def DLS(node, goal, limit, path, visited):

    visited.add(node)
    path.append(node)

    print("Visiting:", node, "| Depth Limit:", limit)

    # Check goal
    if node == goal:
        return True

    # Stop searching at depth limit
    if limit == 0:
        path.pop()
        return False

    # Explore child nodes
    for child in children(node):

        if child not in visited:

            if DLS(
                child,
                goal,
                limit - 1,
                path,
                visited
            ):
                return True

    # Backtracking
    path.pop()

    return False


# ==========================================
# MAIN PROGRAM
# ==========================================

start = 'A'
goal = 'G'
depth_limit = 2

path = []
visited = set()

print("========== DLS SEARCH PROJECT ==========")

print("\nTree Structure:")
show_tree(start)

print("\nStart Node:", start)
print("Goal Node:", goal)
print("Depth Limit:", depth_limit)

print("\n========== DLS SEARCH RESULT ==========")

result = DLS(
    start,
    goal,
    depth_limit,
    path,
    visited
)

if result:
    print("\nGoal Found:", goal)
    print("Traversal Path:", " -> ".join(path))
else:
    print("\nGoal Not Found Within Depth Limit!")
    print("Visited Nodes:", " -> ".join(visited))
