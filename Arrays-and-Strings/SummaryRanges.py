# LeetCode 228
# https://leetcode.com/problems/summary-ranges/
def summaryRanges(nums):
    i = 0
    l = []
    while i < len(nums):
        start = nums[i]
        while i < len(nums) - 1 and nums[i] + 1 == nums[i+1]:
            i += 1
        
        if start != nums[i]:
            l.append(str(start) + '->' + str(nums[i]))
        else:
            l.append(str(nums[i]))
        
        i += 1

    return l

nums = [0,1,2,4,5,7]
print(summaryRanges(nums))