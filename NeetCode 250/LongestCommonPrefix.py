# LeetCode 14
# https://leetcode.com/problems/longest-common-prefix/description/
def longestCommonPrefix(strs):
    # We initialise our answer or result to empty string
    res = ""
    # We loop through each character in each of the strings in the strs list of strings
    for i in range(len(strs[0])): # We loop till the last character of the first string
        for s in strs: # We loop through each string in strs
            if i == len(s) or s[i] != strs[0][i]: # If we reach the end of current string or if the ith character at s string does not match the ith character of first string in strs, we return the answer which is res
            # Basically, we are comparing ith character of each string in strs with the ith character of first string in the strs list
                return res
        # We add the ith character of s string or strs[0][i] to res
        res += strs[0][i]
    # In the end, if there is no common prefix, we just return the answer that is res
    return res

strs = ["flower","flow","flight"]
print(longestCommonPrefix(strs))