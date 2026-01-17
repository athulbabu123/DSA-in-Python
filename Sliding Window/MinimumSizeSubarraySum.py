# LeetCode 209
# https://leetcode.com/problems/minimum-size-subarray-sum/
def minSubArrayLen(target,nums):
    length = float('inf')
    l = 0
    summ = 0

    for r in range(len(nums)):
        summ += nums[r]

        while summ > target and not summ - nums[l] < target:
            summ -= nums[l]
            l += 1
            w = r-l+1
            length = min(length,w)
    return length
target = 11
nums = [1,2,3,4,5]
print(minSubArrayLen(target,nums))