# LeetCode 33
# https://leetcode.com/problems/search-in-rotated-sorted-array/
def search(nums, target):
    # Find the index of minimum element

    l = 0
    r = len(nums) - 1

    while l < r:
        m = (l+r) // 2
        if nums[m] > nums[r]:
            l = m + 1
        else:
            r = m
    
    # set minimum index as left or right
    min_i = l

    # We have 3 cases
    # Case 1 - minimum element is at the first index (no rotation or array is rotated n times)
    if min_i == 0:
        l = 0
        r = len(nums) - 1
    # Case  2 - target is to the left of minimum element
    elif target >= nums[0] and target <= nums[min_i-1]:
        l = 0
        r = min_i - 1
    # Case 3 - target is to the right of minimum element
    else:
        l = min_i
        r = len(nums) - 1

    # We perform normal binary search
    while l <= r:
        if target > nums[m]:
            l = m+1
        elif target < nums[m]:
            r = m-1
        else:
            return m
    return -1