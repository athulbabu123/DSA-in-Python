# LeetCode 252
# https://leetcode.com/problems/meeting-rooms/
# Overlapping Intervals
# Solution Link(video) https://www.youtube.com/watch?v=PaJxqZVPhbg&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=37&t=49s

def canAttendMeetings(intervals):
    '''
    We are given a list of intervals that has start time and end time of a meeting. We need to return whether a person can attend all meetings without overlapping
    '''
    # First we sort the intervals based on start time
    intervals.sort(key = lambda i: i.start)
    # Now we iterate through each interval
    for i in range(1,len(intervals)):
        interval1 = intervals[i-1]
        interval2 = intervals[i]

        # If they are overlapping, we need to return false
        if interval1.start < interval2.end:
            return False
    # If we haven't return false yet, then we can attend all meetings without overlapping. So return True
    return True