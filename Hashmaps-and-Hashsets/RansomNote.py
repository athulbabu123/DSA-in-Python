# LeetCode 383
# https://leetcode.com/problems/ransom-note/description/
def canConstruct(ransomNote,magazine):
    # Get the count of each character in magzine
    d = {}
    for m in magazine:
        if m not in d:
            d[m] = 1
        else:
            d[m] = d[m] + 1
    
    # Loop through each character in ransom
    # If the character is in d, decrement the corresponding value and continue looping, else return false

    for r in ransomNote:
        if r in d:
            d[r] = d[r] - 1
        else:
            return False
    return True