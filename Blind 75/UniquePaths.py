# LeetCode 62
# https://leetcode.com/problems/unique-paths/description/
# Dynamic Programming

def uniquePaths(m,n):
    # We will be using bottom up DP approach
    # Initially we set all elements to be 1
    # We only iterate from [1,1] - skip the first row and column
    # The idea is simple. You can move either right or down and you are starting from left top position and you need to reach bottom right position. Now from top left, you can either move down or move right. You are in the first position of first row. If you need to get to next position in that row, you can only move right to reach there. Because if you move down, then for you to reach row 1, you need to move up which is not allowed. So for all the positions in the first row, you can only move right to get there, so number of paths will be 1 for each position in the first row. Similarly, you are in the first position of first column. If you need to get to the next position in the column, you can only move down, because if you move right, then you need to move left to get there which is not allowed. So to get to any position in that column, you can only move down. So number of paths will be one for each position in that column.
    # Now, from position [1,1] onwards, you can reach [1,1] either by moving right then down or moving down then righ. So number of path is one. We can see that it is the sum of paths in the same position of previous row and previous column. So we can come up with the equation paths at [i,j] will be equal to the sum of paths at [i-1,j] and paths at [i,j-1]. So we can use this equation to build our dp table. Now we need to return the paths to reach the bottom right which is the position [m-1,n-1]. So we know it will stored in the dp table at [m-1,n-1]. So we can return that as the answer after the loop ends.
    dp = [[1] * n for _ in range(m)]
    for i in range(1,m):
        for j in range(1,n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    return dp[m-1][n-1]