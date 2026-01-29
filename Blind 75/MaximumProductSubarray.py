# LeetCode 152
# https://leetcode.com/problems/maximum-product-subarray/
# Dynamic Programming
def maxProduct(nums):
    # Initially set res = max(nums) since the edge cases may have array like this [-1] and we want to return -1 not 0
    res = max(nums)
    # Initially current max and current min will be both 1
    currMax, currMin = 1,1
    # For each number, we are going to compute the current maximum (in case of positive numbers) and current minimum (in case of negative numbers)
    for num in nums:
        # Store the current max in temp since we need that for calculating current min
        temp = currMax
        # Set the current max to the maximum of current max times num and current min times num and num itself
        currMax = max(currMax * num, currMin * num, num)
        # Similarly set current min to the minimum of current max times num and current min times num and num itself
        currMin = min(temp * num, currMin * num, num)
        # Set the res to max of res and current max
        res = max(res, currMax)
    # In the end, return the res
    return res