# LeetCode 271
# https://leetcode.com/problems/encode-and-decode-strings/description/
# Strings
# Solution Link(video) https://www.youtube.com/watch?v=B1k_sxOSgv8&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=57

def encode(strs):
    res = ""
    for s in strs:
        res += str(len(s)) + "#" + s # For each word, we add the length of the word and '#' as the encoding
    return res

def decode(s):
    res = []
    i = 0
    while i < len(s): # We iterate till the end of string
        j = i
        while s[j] != "#": # We need to find the length of word. For example, if the encoded string is like this "10#1234567890", then we need to get the length, which is 10. We get that by iterating from i(index 0) till we see the '#' symbol
            j += 1
        length = int(s[i:j]) # After we have seen the '#', we will having the string '10', we need to convert it to integer
        word = s[j+1:j+length+1] # The word will be from j+1 since j points to '#' and it will be till j+length(we added a 1 since the last index is not included)
        res.append(word) # We add the word to the list
        i = j + length + 1 # Increment i to the next possible length of encoded word or to the end of string in the end
    return res # Return the answer