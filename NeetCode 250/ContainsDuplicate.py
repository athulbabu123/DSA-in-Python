# LeetCode 217
# https://leetcode.com/problems/contains-duplicate/description/
def containsDuplicate(nums):
    s = set(nums)
    return len(s) != len(nums)

# A better approach
def containsDuplicate(nums):
    # To detect duplicates, we use hash set
    # Create an empty set
    s = set()
    # We loop through each item in nums
    # If it is already in the set, then there exists duplicate and we immediately return true
    for num in nums:
        if num in s:
            return True
        # If it is not in the set, add it to the set
        s.add(num)
    # After we loop through each element and we haven't return true, then return false
    return False