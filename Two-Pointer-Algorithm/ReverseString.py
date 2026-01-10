# LeetCode 344
# https://leetcode.com/problems/reverse-string/
def reverseString(s):
    left = 0
    right = len(s) - 1

    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
    