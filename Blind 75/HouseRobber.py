# LeetCode 198
# https://leetcode.com/problems/house-robber/description/
# Dynamic Programming

def rob(nums):
    # We use bottom up DP approach
    # We need a dp array to store the result
    # We need to take care of edge cases like when n=1 or 2
    n = len(nums)
    if n == 1: return nums[0]
    if n == 2: return max(nums[0],nums[1])
    # Initialise a dp array
    dp = [0] * n
    # We set our base cases
    dp[0] = nums[0]
    dp[1] = max(nums[0],nums[1])
    # We iterate from 2 till n
    for i in range(2,n):
        # We can choose the house or skip the house
        # If we choose the house, then we can add the num at house before the previous to this
        # Else we can leave the house and set the num at previous house
        # We need to maximise the amount, so use max
        dp[i] = max(nums[i] + dp[i-2],dp[i-1])
    # In the end, return dp[n-1], it has the result
    return dp[n-1]