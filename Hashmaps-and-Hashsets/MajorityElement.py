# LeetCode 169
# https://leetcode.com/problems/majority-element/description/
from collections import defaultdict
def majorityElement(nums):
    counter = defaultdict(int)
    for num in nums:
        counter[num] += 1
    
    majorityVal = max(counter.values())
    for key in counter.keys():
        if counter[key] == majorityVal:
            return key