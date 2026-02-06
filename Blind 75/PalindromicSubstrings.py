# LeetCode 647
# https://leetcode.com/problems/palindromic-substrings/
# Dynamic Programming - Arrays and Strings
# Solution Link(video) https://www.youtube.com/watch?v=4RACzI5-du8&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=56

def countSubstrings(s):
    count = 0
    for i in range(len(s)):
        l = r = i
        while l >= 0 and r < len(s) and s[l] == s[r]:
            count += 1
            l -= 1
            r += 1
        l,r = i,i+1
        while l >= 0 and r < len(s) and s[l] == s[r]:
            count += 1
            l -=1
            r +=1
    return count