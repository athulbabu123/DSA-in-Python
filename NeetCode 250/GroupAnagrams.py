# LeetCode 49
# https://leetcode.com/problems/group-anagrams/
from collections import defaultdict
def groupAnagrams(strs):
    # We are going to use a default dictionary for this problem. It is a special kind of dictionary like counter
    # We initialise our dictionary as empty. Let's call this ans
    ans = defaultdict(list) # Every key in this dictionary is going to have a list as its value
    # We iterate through each string in strs
    for s in strs:
        # We are using a count array to get the count of character of each string
        # We initialize it with 26 zeroes since we have 26 lower case letters
        count = [0] * 26
        # Next we iterate through each character in the string
        for ch in s:
            # We increment the count of that character in the count array
            count[ord(ch)-ord('a')] += 1 # ord(ch) - ord('a) gives the index of that character. For example, if the character is c, then it gives 2 as the index, so we increment count[2] by 1
        # After looping through all character of the string. we need to add this array as the key of our dictionary. Since we cannot use a mutable object like list as key, we make it a tuple
        key = tuple(count)
        # Now we append the string to the values of this key
        ans[key].append(s)
    # After iterating all the string, we return the values of the dictionary that are the list of anagrams grouped together as a list
    return list(ans.values())