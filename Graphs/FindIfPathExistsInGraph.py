# LeetCode 1971
# https://leetcode.com/problems/find-if-path-exists-in-graph/
from collections import defaultdict
def validPath(n,edges,source,destination):
    graph = defaultdict(list)
    # Build up the adjacency list
    for u,v in edges:
        graph[u].append(v)
        graph[v].append(u)
    
    def dfs(node):
        if node == destination:
            return True
        
        for neigbor in graph[node]:
            if neigbor not in seen:
                seen.add(neigbor)
                if dfs(neigbor):
                    return True
        return False
                

    seen = set()
    seen.add(source)
    return dfs(source)

    # Time : O(V+E)
    # Space : O(V+E)
