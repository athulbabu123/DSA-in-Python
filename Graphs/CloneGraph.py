# LeetCode 133
# https://leetcode.com/problems/clone-graph/
def cloneGraph(node):
    # If the node is null, return null
    if not node:
        return None
    
    # We actually need to map the old node to new node, so we use a hash map
    old_to_new = {}

    # We start with the given node
    start = node

    # We also use a hash set to keep track of visited nodes
    visited = set()
    visited.add(start)

    # We use a stack to iteratively traverse through each node
    stk = [start]

    while stk:
        node = stk.pop()
        old_to_new[node] = Node(node.val)

        for neigbor in node.neighbors:
            if neigbor not in visited:
                visited.add(neigbor)
                stk.append(neigbor)
    
    # After traversing the graph, we have copy of nodes, now we need clone the connections
    for old_node,new_node in old_to_new.items():
        for neigbor in old_node.neighbors:
            new_neighbor = old_to_new[neigbor]
            new_node.neighbors.append(new_neighbor)
    
    # Return the reference of cloned graph
    return old_to_new[start]

    # Time : O(V+E)
    # Space : O(V)