# LeetCode 261
# https://leetcode.com/problems/graph-valid-tree/description/
# Graph

from collections import defaultdict
def validTree(n,edges):
    '''
    We are given a graph. We need to check if it is a valid tree. A valid tree is a connected graph with no cycle, that is, all nodes are connected and there is no cycle in the graph. We do this by first making the graph from the given list of edges and then doing a dfs.
    '''
    if n == 0: return False # If there are no nodes, it is still a valid tree
    graph = defaultdict(list) # We are going to convert the edges as a adjacency list
    for u,v in edges:
        graph[u].append(v) # We need to do both of these, since it is an undirected gragh, that is, u has arrow to v and v has arrow to u
        graph[v].append(u) # We need to do both of these, since it is an undirected gragh, that is, u has arrow to v and v has arrow to u
    
    visited = set() # We use a visited set to keep track of visited nodes
    def dfs(i,prev): # We pass in a prev becuase since the grapgh is undirected, the node u has arrow to node v and node v has arrow to node u, so after we have seen node u, we go to node v, but in node v, if we look there is node u as its neighbor, and it interprets as there is a cycle and returns False, but that is not true, so we pass a prev to know from where this traversal came, so we don't look at the same node again and never return False incorrectly.
        if i in visited: # If we already visited this node, then this forms a cycle, so return False immediately
            return False
        visited.add(i) # If it is not in visited, then we add it to the visited nodes and iterate through its neighbors
        for nei in graph[i]:
            if nei == prev: # If the neighbor is the one we just saw, we don't want to see that again and report cycle, which is going to return False as answer which is incorrect
                continue
            if not dfs(nei,i): # If the dfs of neighbor is False, we return False
                return False
        return True
    
    return dfs(0) and n == len(visited) # We start from first node(node 0) and pass -1 as previous since it is the first node and node -1 doesn't exist in the graph. We also need to check whether all nodes are connected, that is our second condition for valid tree, so we write the second condition. If the length of visited is equal to number of nodes n, then we have seen all the nodes in graph. Hence it is a valid tree.

