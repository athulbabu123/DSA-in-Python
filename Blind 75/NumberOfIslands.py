# LeetCode 200
# https://leetcode.com/problems/number-of-islands/description/
# Graphs

def numIslands(grid):
    # We iterate through each position in the grid. If we find a 1, then we increment the no of islands by 1 and set it to 0 so that we don't count that again. Also we need to set the adjacent 1s to be 0 since they are all part of this island and we don't want to count it twice.
    m,n = len(grid), len(grid[0])

    # This function basically sets all adjacent 1s to 0
    def dfs(i,j):
        if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != "1":
            return
        else:
            grid[i][j] = "0"
            dfs(i+1,j)
            dfs(i,j+1)
            dfs(i-1,j)
            dfs(i,j-1)


    numIslands = 0
    for i in range(m):
        for j in range(n):
            if grid[i][j] == "1":
                numIslands += 1
                dfs(i,j)
    return numIslands

    # Time : O(m*n)
    # Space : O(m*n)