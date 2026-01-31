# LeetCode 207
# https://leetcode.com/problems/course-schedule/description/
# Graph - Cycle Detection

from collections import defaultdict
def canFinish(numCourses,prerequisites):
    '''
    So you are given a number of courses and the prerequisites for the courses. You need to return whether you can finish all the courses or not. So if the number of courses are 3 and the prerequisites are [[0,1],[1,2]]. Here to take course 0, you have to take course 1 and to take course 1, you have to take course 2. Since course 2 does not have any prerequisites, you can take that course. After that, you can take course 1 and then course 0. So, you can finish all the courses. So, you return True. But the prerequisites was like this [[0,1],[1,2],[2,0]]. Then, in order to take course 2, you have to take course 0. But to take course 0, you have to course 1, again for taking course 1, you have to take course 2. So you cannot finish all the courses. Hence, you will return False in this case.
    So to break down the problem into simple logic, you want to return whether the graph(represented as edges in prerequisites) contains cycle or not. This is becuase, in the second case, in order to take course 2, you need to take course 0, to take course 0, you have to take course 1, to take course 1, you have to take course 2. So it is like 2->0->1->2. So this forms a cycle and you cannot finish all the courses, so you return False. So if the graph contains cycle, we return False, otherwise return True.
    For each node, it can have states like VISITED, VISITING, and UNVISITED. We perform DFS on the graph. For each node, if it is UNVISITED, we immediately set to VISITING, meaning we are currently processing this node. Now that we are visiting this node, we need to know if we can finish this course. For that we iterate through this node's connections and if we can finish this course, then we set this node to VISITED. Now for each of the connected nodes, we will be doing the same thing until we have processed all nodes in the graph.
    If all nodes are set to VISITED, then we return True. If we encounter a VISITING node while processing a node, we return False.
    '''
    # We first convert the given list of edges to an adjacency list
    # For that we will use default dictionary from collections
    graph = defaultdict(list)
    for u,v in prerequisites:
        graph[u].append(v)

    # Define our constants
    UNVISITED = 0
    VISITING = 1
    VISITED = 2
    # We will use a state array to store the state of each node. Initially it is all going to be UNVISITED
    states = [UNVISITED] * numCourses

    # We need to do dfs, so we define our dfs function
    def dfs(node):
        # We get the state of the node from states arrau
        state = states[node]
        # If the state is unvisited, then we are seeing the same node while processing its neighbors. So there is a cycle. So we return False
        if state == VISITING: return False
        # If the state is visited, then it means that we can finish this course, so return True.
        elif state == VISITED: return True

        # If the above two are not the case, that is we are seeing this node for the first time. Then we need to set the state as visiting and we need to iterate through it neighbors.
        states[node] = VISITING
        for neigbor in graph[node]:
            if not dfs(neigbor): return False
        # If all the neighbors were successfully traversed without returning False, then we can finish this course. So set the state as visited and return True
        states[node] = VISITED
        return True

    # We need to check for every course can we finish it or not
    for i in range(numCourses):
        # If any course cannot be finished, then we return False
        if not dfs(i):
            return False
    # If we get here without returning False, then we can finish all courses, so we return True
    return True