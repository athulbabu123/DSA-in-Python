# LeetCode 1
# https://leetcode.com/problems/two-sum/description/
# HashMap
# Solution Link(video) https://www.youtube.com/watch?v=aRE7Nxb3Qfs

def twoSum(nums, target):
    d = {} # This is our hashmap

    for i,num in enumerate(nums):
        diff = target - num
        if diff in d:
            return [i,d[diff]]
        d[num] = i