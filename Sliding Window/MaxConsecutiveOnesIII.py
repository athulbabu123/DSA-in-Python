# LeetCode 1004
# https://leetcode.com/problems/max-consecutive-ones-iii/
def longestOnes(nums,k):
    n = len(nums)
    max_w = 0
    num_zeroes = 0
    l = 0

    for r in range(n):
        if nums[r] == 0:
            num_zeroes += 1

        # While window is invalid, move l and if nums[l] is zero decrement num_zeroes
        while num_zeroes > k:
            if nums[l] == 0:
                num_zeroes -= 1
            l += 1
        
        # Now that the window is valid, calculate the width
        w = r - l + 1

        # If this is greater than max_w, change the max_w
        max_w = max(max_w,w)
    return max_w