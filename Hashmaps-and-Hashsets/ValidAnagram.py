# LeetCode 242
# https://leetcode.com/problems/valid-anagram/description/
def isAnagram(s,t):
    d = {}
    for m in s:
        if m not in d:
            d[m] = 1
        else:
            d[m] = d[m] + 1
    
    # Loop through each character in ransom
    # If the character is in d, decrement the corresponding value and continue looping, else return false

    for r in t:
        if r in d:
            d[r] = d[r] - 1
            if d[r] == 0:
                del d[r]
        else:
            return False
    return True