# LeetCode 133
# https://leetcode.com/problems/clone-graph/description/
# Graphs


def cloneGraph(node):
    # Here we need to clone the given graph and return the reference to it.
    # Firstly, handle one simple edge case.
    if not node:
        return None
    # We use a hashmap to map old nodes to new nodes.
    old_to_new = {}
    # Now we start with the given node.
    # We are going to do dfs traversal.
    # So we need a stack and for keeping track of visited nodes, we use a hashset.
    start = node # We are storing the node to start, so that we can return the reference to this node in the end.
    visited = set()
    visited.add(start)
    stk = [start]

    while stk:
        node = stk.pop() # This is the old node, that is, node of given graph
        # We create a copy of this node with the same value and map it to this node in hashmap
        old_to_new[node] = Node(node.val)
        # Now we need iterate through the neighbors of the node
        for neighbor in node.neighbors:
            # We will process it only if we haven't seen it yet
            if neighbor not in visited:
                # We add it to visited and stack
                visited.add(neighbor)
                stk.append(neighbor)
    # After the dfs, we will have the nodes copied, but we need to clone the connections.
    # For that, we use the hashmap
    for oldNode, newNode in old_to_new.items(): # This basically gets the old nodes given and the corresponding new nodes we cloned
        # We need to go through the connections(neighbors) of the old node and copy that connections to the new node
        for neighbor in oldNode.neighbors:
            # We need to map the corresponding neighbor we created(cloned node) to the neighbors list of the new node(cloned)
            newNode.neighbors.append(old_to_new[neighbor])
    # In the end, return the reference to the start node from old to new hashmap
    return old_to_new[start]