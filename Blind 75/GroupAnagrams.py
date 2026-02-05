# LeetCode 49
# https://leetcode.com/problems/group-anagrams/
# defaultdict or Hashmap
# Solution Link(video) https://www.youtube.com/watch?v=eDmxPfVa81k

from collections import defaultdict
def groupAnagrams(strs):
    ans = defaultdict(list)
    for s in strs:
        count = [0] * 26
        for c in s:
            count[ord(c)-ord('a')] += 1
        key = tuple(count)
        ans[key].append(s)
    return list(ans.values())