# LeetCode 242
# https://leetcode.com/problems/valid-anagram/
# Counter or Hashmap
# Solution Link(video) http://youtube.com/watch?v=_cCTcPQik6A

from collections import Counter
def isAnagram(s,t):
    c1 = Counter(s)
    c2 = Counter(t)
    return c1 == c2