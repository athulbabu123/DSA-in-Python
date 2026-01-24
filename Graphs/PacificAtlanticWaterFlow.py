# LeetCode 417
# https://leetcode.com/problems/pacific-atlantic-water-flow/description/
from collections import deque
def pacificAtlantic(heights):
    # We are going to perform bfs 2 times so we need a queue
    # Also we are going to store the coordinates in a hash set, so we need set

    # For pacific ocean, we need p_que and p_seen
    p_que = deque()
    p_seen = set()

    # For atlantic ocean, we need a_que and a_seen
    a_que = deque()
    a_seen = set()

    # We need to get no of rows and columns
    m, n = len(heights), len(heights[0])

    # For pacific ocean, we need to append the coordinates of first row and first column to the queue

    # For the first row
    for j in range(n):
        p_que.append((0,j))
        p_seen.add((0,j))

    # For the first column, except the first row (since it will add (0,0) 2 times)
    for i in range(1,m):
        p_que.append((i,0))
        p_seen.add((i,0))

    # We need to do the same for atlantic ocean

    # For the last column
    for i in range(m):
        a_que.append((i,n-1))
        a_seen.add((i,n-1))
    
    # For the last row, without last element
    for j in range(n-1):
        a_que.append((m-1,j))
        a_seen.add((m-1,j))
    
    # We now need to write the bfs function
    # It is going to have a queue and seen set as parameter, so we can call this function 2 times - one for pacific and other for atlantic

    def get_coordinates(que,seen):
        # Get the coordinates from queue
        # While we have a queue, we need to continue iterating
        while que:
            i,j = que.popleft()
        # For each neighbor of the current coordinate, we need to check if the neighbor coordinate can flow into the ocean
            for i_off, j_off in [(0,1),(1,0),(-1,0),(0,-1)]:
                # Set r and c as i + i_off and j + j_off respectively
                r, c = i + i_off, j + j_off
                # If this is a valid coordinate and it can flow into the current coordinate and they are not in seen set(means they we not seen previously)
                if 0 <= r < m and 0 <= c < n and heights[r][c] >= heights[i][j] and (r,c) not in seen:
                    # Append the coordinate to queue and seen set
                    que.append((r,c))
                    seen.add((r,c))
            # In the end, return the seen set
        return seen
    
    # For pacific, get the coordinates
    p_coordinates = get_coordinates(p_que,p_seen)

    # For atlantic, get the coordinates
    a_coordinates = get_coordinates(a_que,a_seen)

    # Return the list of common coordinates in pacific and atlantic coordinates(Intersection)
    return list(p_coordinates.intersection(a_coordinates))

    # Time : O(m*n)
    # Space : O(m*n)