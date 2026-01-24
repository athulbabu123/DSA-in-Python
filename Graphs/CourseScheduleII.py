# LeetCode 210
# https://leetcode.com/problems/course-schedule-ii/description/
from collections import defaultdict
def findOrder(numCourses,prerequisites):
    graph = defaultdict(list)

    for a,b in prerequisites:
        graph[a].append(b)

    UNVISITED = 0
    VISITING = 1
    VISITED = 2

    states = [UNVISITED] * numCourses

    def dfs(node):
        state = states[node]

        if state == VISITED: return True
        elif state == VISITING: return False
        
        states[node] = VISITING

        for neigbor in graph[node]:
            if not dfs(neigbor):
                return False
        
        states[node] = VISITED
        return True

    

    for i in range(numCourses):
        if not dfs(i):
            return False
    return True

    # Time : O(N+E)
    # Space : O(N+E)