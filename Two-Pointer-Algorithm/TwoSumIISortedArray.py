# LeetCode 167
# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
def twoSum(numbers, target):
    left = 0
    right = len(numbers) - 1
    while left <= right:
        if numbers[left] + numbers[right] > target:
            right -= 1
        elif numbers[left] + numbers[right] < target:
            left += 1
        else:
            return [left+1,right+1]