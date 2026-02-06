# LeetCode 5
# https://leetcode.com/problems/longest-palindromic-substring/description/
# Dynamic Programming - Arrays and Strings
# Solution Link(video) https://leetcode.com/problems/longest-palindromic-substring/description/

def longestPalindrome(s):
    res = ""
    resLen = 0
    for i in range(len(s)):
        l = r = i
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if (r-l+1) > resLen:
                res = s[l:r+1]
                resLen = r-l+1
            l -= 1
            r += 1
        l,r = i,i+1
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if (r-l+1) > resLen:
                res = s[l:r+1]
                resLen = r-l+1
            l -= 1
            r += 1
    return res