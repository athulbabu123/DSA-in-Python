# LeetCode 125
# https://leetcode.com/problems/valid-palindrome/
# Two Pointer
# Solution Link(video) https://www.youtube.com/watch?v=Nxzstmv_U0U

def isPalindrome(s):
    # We use two pointers l and r. l starts from start of string and r starts from end of string. We iterate till they meet each other.
    l = 0
    r = len(s) - 1
    while l < r:
        if not s[l].isalnum(): # If it is not an alphabet or number, skip it
            l += 1
            continue
        if not s[r].islanum(): # If it is not an alphabet or number, skip it
            r -= 1
            continue
        if s[l].lower() != s[r].lower(): # If they don't match, return False immediately
            return False
        l += 1
        r -= 1
    return True # If we haven't return False, return True