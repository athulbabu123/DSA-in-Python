# LeetCode 33
# https://leetcode.com/problems/search-in-rotated-sorted-array/
# Binary Search
# Solution Link(video) https://www.youtube.com/watch?v=4Ik1nCLjwcI

def search(nums,target):
    # We try to find the pivot position from where the rotation happens. In other words, find the position of min element in the array. Then perform 2 binary search - 1 from start till pivot and 2 from pivot till end of array. If the first one returns -1 return the second one as answer
    # Part 1 - finding pivot position
    # For simplicity keep the length of array as n
    n = len(nums)
    l, r = 0,n-1
    while l < r:
        m = (l+r) // 2
        if nums[m] > nums[r]:
            l = m + 1
        else:
            r = m
    # The l or r is the pivot position
    pivot = l
    # Part 2 - binary search
    def binarySearch(nums,start,end,target):
        while start < end:
            middle = (start+end)//2
            if target > nums[middle]:
                start = middle + 1
            elif target < nums[middle]:
                end = middle - 1
            else:
                return middle
        return -1
    # We perform 2 binary searches and store the results in ans1 and ans2
    ans1 = binarySearch(nums,0,pivot,target)
    if ans1 == -1:
        return binarySearch(nums,pivot,n-1,target)
    else:
        return ans1