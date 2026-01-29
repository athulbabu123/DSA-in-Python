# LeetCode 268
# https://leetcode.com/problems/missing-number/description/
# Cyclic sort - there are other ways also
def missingNumber(nums):
    # Perform cyclic sort
    i = 0
    while i < len(nums):
        correct_index = nums[i]
        if nums[i] < len(nums) and nums[i] != nums[correct_index]:
            nums[i], nums[correct_index] = nums[correct_index], nums[i]
        else:
            i += 1
    
    # We iterate through the array and if the element at i is not equal to i, return i
    for i in range(len(nums)):
        if nums[i] != i:
            return i
    # If we iterated through the array without returning any answer, return len(nums)
    return len(nums)

# There is another approach to this problem
# We get the sum of of elements in the range [0,n] and subtract it from the sum of elements in the given array
# The difference is the answer
def missingNumber(nums):
    sum1 = 0
    for i in range(len(nums)):
        sum1 += i
    sum2 = sum(nums)
    return sum1 - sum2

# There is actually a better way to do this
def missingNumber(nums):
    # We set ans = len(nums) and for each element in nums, we add the difference of nums[i] and i to the ans and in the end, we return ans
    ans = len(nums)
    for i in range(nums):
        ans += (i-nums[i])
    return ans