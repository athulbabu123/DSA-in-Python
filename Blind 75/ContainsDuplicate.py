# LeetCode 217
# https://leetcode.com/problems/contains-duplicate/description/
def containsDuplicate(nums):
    s = set(nums)
    return len(s) != len(nums)

# A better approach
def containsDuplicate(nums):
    s = set()
    for num in nums:
        if num in s:
            return True
        s.add(num)
    return False