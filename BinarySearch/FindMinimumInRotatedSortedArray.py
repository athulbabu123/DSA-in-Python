# LeetCode 153
# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/description/
def findMin(nums):
    l = 0
    r = len(nums) - 1

    while l < r:
        m = (l+r) // 2

        if nums[m] > nums[r]:
            l = m + 1
        else:
            r = m
    return nums[l]