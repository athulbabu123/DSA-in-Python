# LeetCode 70
# https://leetcode.com/problems/climbing-stairs/
# Dynamic Programming

def climbStairs(n):
    # We are going to use bottom up DP approach in this problem
    # Initialise dp array with zeroes
    dp = [0] * n
    # For each step, we can either use 1 step at a time or 2 step at a time.
    # We need to return the number of ways we can reach the nth step
    # For step 1, there is actually one way only - use one step at a time
    # For step 2, there is 2 ways - 1 + 1 step or 2 steps
    # For step 3, there is 3 ways - 1 + 1 + 1 step or 2 + 1 steps or 1 + 2 steps
    # For step 4, there is 5 ways - 1 + 1 + 1 + step or 2 + 1 + 1 steps or 1 + 1 + 2 steps or 2 + 2 steps or 2 + 1 + 1 steps
    # Similarly this folllows a pattern of fibonacci problem. For step n, we have step (n-1) + step(n-2) ways
    # We set our base cases
    dp[0] = 1
    dp[1] = 2
    for i in range(2,n):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n-1]