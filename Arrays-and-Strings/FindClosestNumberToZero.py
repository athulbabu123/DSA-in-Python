# LeetCode 2239
# https://leetcode.com/problems/find-closest-number-to-zero/description/

def findClosestNumberToZero(nums) -> int:
    lowest = nums[0]
    for x in nums:
        if abs(x) < abs(lowest):
            lowest = x
    
    if lowest < 0 and abs(lowest) in nums:
        return abs(lowest)
    else:
        return lowest
    

nums = [-4,-2,1,4,8]
print(findClosestNumberToZero(nums))