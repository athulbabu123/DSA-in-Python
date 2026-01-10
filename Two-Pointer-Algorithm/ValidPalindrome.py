# LeetCode 125
# https://leetcode.com/problems/valid-palindrome/description/
def isPalindrome(s):
    l = 0
    r = len(s) - 1
    while l < r:
        if not s[l].isalnum():
            l += 1
            continue
        if not s[r].isalnum():
            r -= 1
            continue
        if s[l].lower() != s[r].lower():
            return False
        l += 1
        r -= 1
    return True