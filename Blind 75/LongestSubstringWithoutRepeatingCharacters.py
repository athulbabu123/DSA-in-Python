# LeetCode 3
# https://leetcode.com/problems/longest-substring-without-repeating-characters/
# Sliding Window
# Solution Link(video) https://www.youtube.com/watch?v=wiGpQwVHdE0&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=49

def lengthOfLongestSubstring(s):
    l = 0
    longest = 0
    sett = set()
    for r in range(len(s)):
        while s[r] in sett:
            sett.remove(s[l])
            l += 1
        sett.add(s[r])
        w = r-l+1
        longest = max(longest,w)
    return longest