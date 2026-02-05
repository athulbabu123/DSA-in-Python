# LeetCode 153
# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
# Binary Search
# Solution Link(video) https://www.youtube.com/watch?v=H2U24n4bcQQ

def findMin(nums):
    # We perform binary search, but since we don't have a target to compare and also the arrays is rotated sorted array, we use nums[m] and nums[r] to find min element
    # Set l and r to 0 and len - 1 respectively
    l, r = 0, len(nums) - 1
    # While left and right meets, perform the below instructions
    while l < r:
        # Find middle element
        m = (l+r) // 2
        # If the middle element is greater than right element, we need to go right, else go left
        if nums[m] > nums[r]:
            l = l + 1
        else:
            r = m # We are not doing r = m - 1 because the element at m may be the answer
    # In the end, when l == r, return element at l or r
    return nums[l]