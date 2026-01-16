# LeetCode 875
# https://leetcode.com/problems/koko-eating-bananas/description/
from math import ceil
def minEatingSpeed(piles,h):
    def k_works(k):
        hours = 0
        for pile in piles:
            hours += ceil(pile/k)
        return hours <= h
    
    l = 1
    r = max(piles)

    while l < r:
        m = (l+r) // 2
        if k_works(m):
            r = m
        else:
            l = m + 1
    return l