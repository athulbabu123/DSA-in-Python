# LeetCode 3
# https://leetcode.com/problems/longest-substring-without-repeating-characters/description/
def lengthOfLongestSubstring(s):
    # set l = 0
    l = 0
    # set longest = 0
    longest = 0
    # Initialize a set
    sett = set()
    # get length of string
    n = len(s)

    for r in range(n):
        # if s[r] is in set, we need remove s[l] until this condition is false, and increment l by 1
        while s[r] in sett:
            sett.remove(s[l])
            l += 1
        # calculate window size
        w = (r - l) + 1
        # if this is greater than longest, set longest as w
        longest = max(longest,w)
    # return the longest variable
    return longest