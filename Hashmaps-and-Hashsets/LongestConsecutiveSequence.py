# LeetCode 128
# https://leetcode.com/problems/longest-consecutive-sequence/
def longestConsecutive(nums):
    s = set(nums)
    longest = 0
    for num in s:
        if num - 1 not in s:
            next_num = num + 1
            length = 1
            while next_num in s:
                length += 1
                next_num += 1
            longest = max(longest,length)
    return longest