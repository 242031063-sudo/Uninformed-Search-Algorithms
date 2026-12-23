
# ==========================================
# ITERATIVE DEEPENING DFS (IDDFS)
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


# Depth Limited Search
def DLS(node, goal, limit, path):

    print("Visiting:", node, "| Remaining Depth:", limit)

    path.append(node)

    if node == goal:
        return True

    if limit == 0:
        path.pop()
        return False

    for child in children(node):

        if DLS(child, goal, limit - 1, path):
            return True

    path.pop()
    return False


# Iterative Deepening DFS
def IDDFS(start, goal, max_depth):

    print("\nStarting IDDFS Search...")

    for depth in range(max_depth + 1):

        print("\nSearching at Depth Limit:", depth)

        path = []

        if DLS(start, goal, depth, path):

            print("\nGoal Found:", goal)
            print("Successful Path:", " -> ".join(path))
            print("Found at Depth:", depth)

            return True

    print("\nGoal Not Found Within Maximum Depth!")
    return False


# ==========================================
# MAIN PROGRAM
# ==========================================

start = 'A'
goal = 'G'
max_depth = 3

print("========== IDDFS SEARCH PROJECT ==========")

print("\nTree Structure:")
show_tree(start)

print("\nStart Node:", start)
print("Goal Node:", goal)
print("Maximum Depth:", max_depth)

print("\n========== IDDFS SEARCH RESULT ==========")

IDDFS(start, goal, max_depth)

# ==========================================
# ITERATIVE DEEPENING DFS (IDDFS)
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


# Depth Limited Search
def DLS(node, goal, limit, path):

    print("Visiting:", node, "| Remaining Depth:", limit)

    path.append(node)

    if node == goal:
        return True

    if limit == 0:
        path.pop()
        return False

    for child in children(node):

        if DLS(child, goal, limit - 1, path):
            return True

    path.pop()
    return False


# Iterative Deepening DFS
def IDDFS(start, goal, max_depth):

    print("\nStarting IDDFS Search...")

    for depth in range(max_depth + 1):

        print("\nSearching at Depth Limit:", depth)

        path = []

        if DLS(start, goal, depth, path):

            print("\nGoal Found:", goal)
            print("Successful Path:", " -> ".join(path))
            print("Found at Depth:", depth)

            return True

    print("\nGoal Not Found Within Maximum Depth!")
    return False


# ==========================================
# MAIN PROGRAM
# ==========================================

start = 'A'
goal = 'G'
max_depth = 3

print("========== IDDFS SEARCH PROJECT ==========")

print("\nTree Structure:")
show_tree(start)

print("\nStart Node:", start)
print("Goal Node:", goal)
print("Maximum Depth:", max_depth)

print("\n========== IDDFS SEARCH RESULT ==========")

IDDFS(start, goal, max_depth)
