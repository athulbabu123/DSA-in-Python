# LeetCode 417
# https://leetcode.com/problems/pacific-atlantic-water-flow/
# Graphs

from collections import deque
def pacificAtlantic(heights):
    # The problem is to return the list of coordinates that can flow into both pacific and atlantic ocean.
    # First we get the no of rows and columns
    m, n = len(heights), len(heights[0])
    # We need queue and seen set for each of the ocean
    # This is for Pacific ocean
    p_que = deque()
    p_seen = set()

    # This is for Atlantic Ocean
    a_que = deque()
    a_seen = set()

    # First we add the coordinates of first row and column to the pacific ocean since they can flow into it.
    for j in range(n):
        p_que.append((0,j))
        p_seen.add((0,j))
    for i in range(1,m):
        p_que.append((i,0))
        p_seen.add((i,0))
    # Next we add the coordnates of last row and column to atlantic ocean since they can flow into it.
    for i in range(m):
        a_que.append((i,n-1))
        a_seen.add((i,n-1))
    for j in range(n-1):
        a_que.append((m-1,j))
        a_seen.add((m-1,j))

    # Now we need a helper function to get all the coordinates that can flow into the given ocean. It takes the queue and seen set of the given ocean as parameters.
    def get_coordinates(que,seen):
        while que: # We will continue searching for new coordinates that can flow into the ocean till the queue is empty
            i,j = que.popleft()
            for i_off,j_off in [(0,1),(1,0),(-1,0),(0,-1)]: # For each coordinate, we are going to check its left,right, top and bottom coordinates.
                r,c = i+i_off, j+j_off
                if 0<=r<m and 0<=c<n and heights[r][c] >= heights[i][j] and (r,c) not in seen: # If the coordinates are valid, and their height is greater than or equal to the current coordinates(means they can flow from there to the current coordinate), and they are not seen earlier, then we add that to the queue and seen set.
                    que.append((r,c))
                    seen.add((r,c))
        return seen # In the end, we return the seen set as the set of coordinates that can flow into the given ocean.
    p_coord = get_coordinates(p_que,p_seen) # We get the set of coordinates that can flow into pacific ocean.
    a_coord = get_coordinates(a_que,a_seen) # We get the set of coordinates that can flow into atlantic ocean.
    return list(p_coord.intersection(a_coord)) # We return the list of common coordinates in them.

    # Time : O(m*n)
    # Space : O(m*n)