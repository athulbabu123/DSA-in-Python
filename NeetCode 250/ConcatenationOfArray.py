# LeetCode 1929
# https://leetcode.com/problems/concatenation-of-array/description/
def getConcatenation(nums):
        # We need to return the ans array, we set it to the given nums array initially
        ans = nums
        # We need to concatenate the nums array, so we do that here
        ans += nums
        # Return the ans array
        return ans