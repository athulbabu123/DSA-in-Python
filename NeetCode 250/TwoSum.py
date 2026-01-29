# LeetCode 1
# https://leetcode.com/problems/two-sum/description/
def twoSum(nums, target):
    # We use a hashmap to store the index of number
    # Create a empty hashmap
    d = {} # d is our hashmap
    # We iterate through each element
    for i,num in enumerate(nums):
        # Calculate the difference between nums[i] aka num and the target
        diff = target - num
        # If this value is in our hashmap, return the value of it and the current index i
        if diff in d:
            return [i,d[diff]]
        # Add the current num with its index to hashmap
        d[num] = i