# LeetCode 217
# https://leetcode.com/problems/contains-duplicate/description/
# HashSet
def containsDuplicate(nums):
    s = set(nums)
    return len(s) != len(nums)

# A better approach
def containsDuplicate(nums):
    # We use Hashset for this problem
    # Initialise an empty set
    s = set()
    # Iterate through each number in the list
    # If the number is already in the set, then it is a duplicate so return True, else add it to the set
    for num in nums:
        if num in s:
            return True
        else:
            s.add(num)
    # If we iterate through all numbers in the list and haven't returned True, then return False
    return False