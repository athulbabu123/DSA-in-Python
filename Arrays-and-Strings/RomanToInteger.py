# LeetCode 13
# https://leetcode.com/problems/roman-to-integer/

def romanToInt(s):
    d = {'M':1000,'D':500,'C':100,'L':50,'X':10,'V':5,'I':1}
    i = 0
    summ = 0
    while i < len(s):
        if i != len(s) - 1 and d[s[i]] < d[s[i+1]]:
            summ += d[s[i+1]] - d[s[s[i]]]
            i += 2
        else:
            summ += d[s[i]]
            i += 1
    return summ

s = 'LXII'
print(romanToInt(s))