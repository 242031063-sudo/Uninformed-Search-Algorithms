
# ==========================================
# BREADTH FIRST SEARCH (BFS)
# ==========================================

from collections import deque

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


# Display the tree
def show_tree(node, prefix="", is_last=True):
    connector = "└── " if is_last else "├── "
    print(prefix + connector + node)

    child_nodes = children(node)

    for i, child in enumerate(child_nodes):
        new_prefix = prefix + ("    " if is_last else "│   ")

        show_tree(
            child,
            new_prefix,
            i == len(child_nodes) - 1
        )


# Breadth First Search Algorithm
def BFS(start, goal):

    queue = deque([start])
    visited = []
    discovered = {start}

    print("\nBFS Traversal:")

    while queue:

        node = queue.popleft()

        visited.append(node)

        print("Visiting:", node)

        # Check goal
        if node == goal:
            print("\nGoal Found:", goal)
            print("Traversal Order:", " -> ".join(visited))
            return True

        # Add children to queue
        for child in children(node):

            if child not in discovered:
                queue.append(child)
                discovered.add(child)

    print("\nGoal Not Found!")
    print("Traversal Order:", " -> ".join(visited))

    return False


# ==========================================
# MAIN PROGRAM
# ==========================================

start = 'A'
goal = 'G'

print("========== BFS SEARCH PROJECT ==========")

print("\nTree Structure:")
show_tree(start)

print("\nStart Node:", start)
print("Goal Node:", goal)

print("\n========== BFS SEARCH RESULT ==========")

BFS(start, goal)
