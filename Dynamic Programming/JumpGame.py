# LeetCode 55
# https://leetcode.com/problems/jump-game/description/
def canJump(nums):
    n = len(nums)
    goal = n-1

    for i in range(n-1,-1,-1):
        if i + nums[i] >= goal:
            goal = i
    return goal == 0

    # Time : O(n)
    # Space : O(1)