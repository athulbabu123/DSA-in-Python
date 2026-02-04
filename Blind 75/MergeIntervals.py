# LeetCode 56
# https://leetcode.com/problems/merge-intervals/description/
# Overlapping intervals
# Solution Link(video) : https://www.youtube.com/watch?v=44H3cEC2fFM&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=35

def merge(intervals):
    '''
    We are given a list of intervals. We need to merge any overlapping intervals and return the list of intervals
    '''
    # First we sort the intervals based on the first value
    intervals.sort(key = lambda interval: interval[0])
    # Next we define res as our answer with the first interval added to it
    res = [intervals[0]]
    # Now we iterate through the rest of the intervals
    for start, end in intervals[1:]:
        # We take the last end value from res
        lastEnd = res[-1][1]
        # If this is greater than the current start, then there is overlapping, we need to merge.
        # We can set the last end as maximum of last end and current start
        if start <= lastEnd:
            res[-1][1] = max(lastEnd,start)
        # If that is not the case, then there is no overlapping and we just add it to res
        else:
            res.append([start,end])
    # In the end, return the answer
    return res