# LeetCode 643
# https://leetcode.com/problems/maximum-average-subarray-i/description/
def findMaxAverage(nums,k):
        # Get the size of array
        n = len(nums)

        # set cur sum = 0
        cur_sum = 0

        # In the first loop, set max avg
        for i in range(k):
            cur_sum += nums[i]
        max_avg = cur_sum / k

        # In the subsequent loops, add nums[i] and subtract nums[i-k]
        for i in range(k,n):
            cur_sum += nums[i]
            cur_sum -= nums[i-k]

            # find average for each window
            avg = cur_sum / k
            
            # if it is greater than max avg, set max avg to current avg
            max_avg = max(max_avg,avg)
        return max_avg