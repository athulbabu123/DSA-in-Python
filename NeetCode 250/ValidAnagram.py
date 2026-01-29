# LeetCode 242
# https://leetcode.com/problems/valid-anagram/
from collections import Counter
def isAnagram(s, t):
        # If the strings are different in length, return False
        if len(s) != len(t):
            return False
        # Counter counts the occurrence of each character in a string and store it as a key value pair like a hashmap
        s_dict = Counter(s)
        t_dict = Counter(t)

        # If the counters of both strings are same, then they have the same elements with same frequency, if they are different, they are not anagrams
        return s_dict == t_dict