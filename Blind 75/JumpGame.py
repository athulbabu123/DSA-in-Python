# LeetCode 55
# https://leetcode.com/problems/jump-game/
# Dynamic Programming - Greedy Approach

def canJump(nums):
    # So in this problem, we need to know whether we can start at position 0 and get to the last index
    # So if the nums array looks like this nums = [2,3,1,1,4], we can start from index 0, move 1 step to index 1 and from there we can jump 3 steps to reach last index. Each element in the nums represent the maximum junp length from that position. If we can reach the last index from first index, we return true, else false.
    # We start from the last index and we check, if we can reach the last index from the previous index. So initially we set the goal position to last index. If we can reach goal position from an index i, then we set i as the new goal position. So in the end, if we reach the first index, that is, goal = 0, then we can reach the last index from 0. So we return True in this case, else return false
    goal = i = len(nums) - 1
    while i >= 0:
        if i + nums[i] >= goal:
            goal = i
    return goal == 0