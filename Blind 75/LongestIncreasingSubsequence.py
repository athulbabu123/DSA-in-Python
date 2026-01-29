# LeetCode 300
# https://leetcode.com/problems/longest-increasing-subsequence/description/
# Dynamic Programming

def lengthOfLIS(nums):
    # So we are usimg bottom up DP approach for this problem
    # So we use dp array of size n where n is the length of the input array
    n = len(nums)
    dp = [1] * n # We are initialising all elements to 1 because if all the elements of array has the same element, then we need to return 1
    # We iterate through each item from element 2(index 1) since the length of subsequence of first element will be 1 which is already set earlier
    for i in range(1,n):
        # We iterate from 0 till ith element(not inclusive of ith element)
        for j in range(i):
            # We need to know if there is a increasing sequence, like if the current element is greater than jth element
            if nums[i] > nums[j]: # It means that there is an increasing subsequence, but we need to know if this is the longest increasing subsequence or we already got the longest increasing subsequence and we assign dp at i to the length of longest increasing subsequence
                dp[i] = max(dp[i], 1 + dp[j]) # We are adding 1 since we add that element to the subsequence that increases the length by 1
    # In the end, just return the maximum value in the dp array which will be the length of longest increasing subsequence, that is, our answer to this probelm
    return max(dp)