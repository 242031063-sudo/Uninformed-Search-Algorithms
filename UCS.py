
# ==========================================
# UNIFORM COST SEARCH (UCS)
# ==========================================

import heapq

# Define weighted graph
graph = {
    'A': [('B', 2), ('C', 4), ('D', 3)],
    'B': [('E', 3), ('F', 5)],
    'C': [('G', 2)],
    'D': [('H', 4)],
    'E': [],
    'F': [],
    'G': [],
    'H': []
}


# Get children of a node
def children(node):
    return graph.get(node, [])


# Display weighted tree
def show_tree(node, prefix="", is_last=True):

    connector = "└── " if is_last else "├── "
    print(prefix + connector + node)

    child_nodes = children(node)

    for i, (child, cost) in enumerate(child_nodes):

        new_prefix = prefix + (
            "    " if is_last else "│   "
        )

        connector_text = f"{child} (Cost: {cost})"

        print(new_prefix + connector_text)

        show_children(child, new_prefix)


def show_children(node, prefix):

    child_nodes = children(node)

    for i, (child, cost) in enumerate(child_nodes):

        connector = "└── " if i == len(child_nodes) - 1 else "├── "

        print(prefix + connector + f"{child} (Cost: {cost})")

        new_prefix = prefix + (
            "    " if i == len(child_nodes) - 1 else "│   "
        )

        show_children(child, new_prefix)


# Uniform Cost Search Algorithm
def UCS(start, goal):

    priority_queue = [(0, start, [start])]

    visited = {}
    
    print("\nUCS Traversal:")

    while priority_queue:

        cost, node, path = heapq.heappop(priority_queue)

        # Skip if a cheaper route was already found
        if node in visited and visited[node] <= cost:
            continue

        visited[node] = cost

        print("Visiting:", node, "| Cost:", cost)

        # Check goal
        if node == goal:

            print("\nGoal Found:", goal)
            print("Minimum Cost:", cost)
            print("Optimal Path:", " -> ".join(path))

            return cost

        # Explore children
        for child, step_cost in children(node):

            new_cost = cost + step_cost

            if child not in visited or new_cost < visited[child]:

                heapq.heappush(
                    priority_queue,
                    (new_cost, child, path + [child])
                )

    print("\nGoal Not Found!")
    return False


# ==========================================
# MAIN PROGRAM
# ==========================================

start = 'A'
goal = 'G'

print("========== UCS SEARCH PROJECT ==========")

print("\nWeighted Graph:")

print("A -> B (2), C (4), D (3)")
print("B -> E (3), F (5)")
print("C -> G (2)")
print("D -> H (4)")

print("\nStart Node:", start)
print("Goal Node:", goal)

print("\n========== UCS SEARCH RESULT ==========")

UCS(start, goal)
