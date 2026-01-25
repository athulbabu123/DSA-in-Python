# LeetCode 136
# https://leetcode.com/problems/single-number/
def singleNumber(nums):
    n = len(nums)
    for i in range(1,n):
        nums[i] = nums[i] ^ nums[i-1]
    return nums[n-1]

# Alternate Approach
def singleNumber(nums):
    a = 0
    for num in nums:
        a ^= num
    return a

    # Time : O(n)
    # Space : O(1)