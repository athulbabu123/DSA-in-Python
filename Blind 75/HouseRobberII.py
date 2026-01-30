# LeetCode 213
# https://leetcode.com/problems/house-robber-ii/
# Dynamic Programming

def rob(nums):
    # This is similar to house robber problem. The only difference is the houses are arranges in circular order, so first and last house are adjacent to each other and you can't rob from both the houses.
    # We can use the same approach for the house robber problem in this problem also.
    # But instead of going from 0 to n(length of nums array), we need to do that 2 times. 1 - from 0 till n-1 and 2 - from 1 till n
    n = len(nums)
    # Before getting to that, lets handle some edge cases
    if n == 1: return nums[0]
    if n == 2: return max(nums[0],nums[1])

    # Now that we handled the base cases, we can now start our approach
    # First turn
    dp1  = [0] * n
    # We start from 0 and go till n-1
    # Set the base cases first
    dp1[0] = nums[0]
    dp1[1] = max(nums[0],nums[1])
    for i in range(2,n-1):
        dp1[i] = max(nums[i]+dp1[i-2],dp1[i-1])
    # Second turn
    dp2 = [0] * n
    # Set the base cases
    dp2[1] = nums[1]
    dp2[2] = max(nums[1],nums[2])
    for j in range(3,n):
        dp2[j] = max(nums[j]+dp2[j-2],dp2[j-1])
    # Return the maximum value from both dps
    return max(max(dp1),max(dp2))