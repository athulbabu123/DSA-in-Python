# LeetCode 200
# https://leetcode.com/problems/number-of-islands/description/
def numIslands(grid):
    # Set m and n to no of rows and columns respectively
    m, n = len(grid), len(grid[0])

    # Define dfs function to set each 1 to 0
    def dfs(i,j):
        # If it is not a valid index or it is not a 1, just return
        if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != 1:
            return
        else:
            # Set grid[i][j] to 0 and perform this on its neighbors
            grid[i][j] = '0'
            dfs(i+1,j) # Go down
            dfs(i,j+1) # Go right
            dfs(i-1,j) # Go up
            dfs(i,j-1) # Go left
    
    num_islands = 0
    for i in range(m):
        for j in range(n):
            if grid[i][j] == '1':
                num_islands += 1
                dfs(i,j)
    return num_islands

    # Time : O(m*n)
    # Space : O(m*n)