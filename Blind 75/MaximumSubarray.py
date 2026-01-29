# LeetCode 53
# https://leetcode.com/problems/maximum-subarray/description/
# Arrays
# Amazon Coding Interview Question
def maxSubArray(nums):
    # So we are given an array nums, we need to find the subarray with the maximum sum.
    # So a subarray means continuous non-empty sequence of elements within an array
    # We do this by iterating through the array elements one by one and add their sum to a current sum variable.
    # We initialise max sum to negative infinity and will update if current sum is greater than max sum
    max_sum, cur_sum = float('-inf'), 0
    for num in nums:
        cur_sum += num

        # If cur sum is greater than max sum, set it as max sum
        max_sum = max(max_sum,cur_sum)

        # If the cur sum is negative, set cur sum to 0
        if cur_sum < 0 : cur_sum = 0
    return max_sum