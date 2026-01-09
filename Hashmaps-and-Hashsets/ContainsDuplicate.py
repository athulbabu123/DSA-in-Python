# LeetCode 217
# https://leetcode.com/problems/contains-duplicate/
def containsDuplicate(nums):
    d = {}
    for num in nums:
        if num not in d:
            d[num] = 1
        else:
            d[num] += 1

    for i in d:
        if d[i] > 1:
            return True
    
    return False