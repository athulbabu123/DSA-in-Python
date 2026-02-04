# LeetCode 57
# https://leetcode.com/problems/insert-interval/description/
# Overlapping intervals
# Solution Link(video) : https://www.youtube.com/watch?v=A8NUOmlwOlM&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=34

def insert(intervals,newInterval):
    '''
    We are given a list of intervals and a newInterval. We need to merge if there are any overlapping intervals and return the new set of intervals.
    '''
    # We store the answer in res variable, initially it will be empty.
    res = []
    # We iterate through each interval
    for i in range(len(intervals)):
        # If the ending value of new interval is less than the first value of the current interval, then we add the new interval to the res and return  rest of the intervals
        if newInterval[1] < intervals[i][0]:
            res.append(newInterval)
            return res + intervals[i:]
        # If the first value of new interval is greater than the last value of current interval, then we add the current interval to res, but we cannot add the new interval yet since it may overlap with the remaining intervals
        elif newInterval[0] > intervals[i][1]:
            res.append(intervals[i])
        # If both are not the case, then the intervals overlap with each other, so we need to merge them.
        else:
            # We make the new interval as the list of 2 values - first will be the mimnimum of both the intervals and second will be the maximum of both the intervals
            newInterval = [min(newInterval[0],intervals[i][0],max(newInterval[1],intervals[i][1]))]
    # If we haven't added the new interval to res, add it now
    res.append(newInterval)
    # Finally return the answer
    return res