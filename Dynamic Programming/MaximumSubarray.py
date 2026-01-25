# LeetCode 53
# https://leetcode.com/problems/maximum-subarray/description/
def maxSubarray(nums):
    cur_sum = 0
    max_sum = float('-inf')

    for num in nums:
        cur_sum += num
        max_sum = max(max_sum,cur_sum)

        if cur_sum < 0:
            cur_sum = 0
    return max_sum

    # Time : O(n)
    # Space : O(1)