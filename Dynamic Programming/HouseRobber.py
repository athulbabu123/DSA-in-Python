# LeetCode 198
# https://leetcode.com/problems/house-robber/description/
def rob(nums):
    n = len(nums)

    if n == 1: return nums[0]
    if n == 2: return max(nums[0],nums[1])

    dp = [0] * n

    for i in range(2,n):
        dp[i] = max(dp[i-2],nums[i] + dp[i-2])
    return dp[n-1]
# Bottom Up DP with constant space
def rob(nums):
    n = len(nums)
    if n == 1: return nums[0]
    if n == 2: return max(nums[0],nums[1])
    prev, cur = nums[0], max(nums[0],nums[1])

    for i in range(2,n):
        prev, cur = cur, max(cur,nums[i] + prev)
    return cur