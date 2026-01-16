# LeetCode 35
# https://leetcode.com/problems/search-insert-position/description/
def searchInsert(nums, target):
    n = len(nums)
    l = 0
    r = n - 1

    while l <= r:
        m = l + ((r-l) // 2)
        if target > nums[m]:
            l = m + 1
        elif target < nums[m]:
            r = m - 1
        else:
            return m
        if nums[m] < target:
            return m + 1
        else:
            return m