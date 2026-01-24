# LeetCode 994
# https://leetcode.com/problems/rotting-oranges/
from collections import deque
def orangesRotting(grid):
    num_fresh = 0
    q = deque()
    m, n = len(grid), len(grid[0])

    EMPTY, FRESH, ROTTEN = 0,1,2

    for i in range(m):
        for j in range(n):
            if grid[i][j] == FRESH:
                num_fresh += 1
            elif grid[i][j] == ROTTEN:
                q.append((i,j))
    
    if num_fresh == 0:
        return 0
    
    minutes = -1
    while q:
        q_size = len(q)
        minutes += 1
        for _ in range(q_size):
            i,j = q.popleft()
            for r,c in [(i,j+1),(i+1,j),(i-1,j),(i,j-1)]:
                if 0 <= r < m and 0 <= c < n and grid[r][c] == FRESH:
                    grid[r][c] = ROTTEN
                    num_fresh -= 1
                    q.append((r,c))
    return minutes if num_fresh == 0 else -1

    # Time : O(m*n)
    # Space : O(m*n)

grid = [[2,1,1],[0,1,1],[1,0,1]]
print(orangesRotting(grid))