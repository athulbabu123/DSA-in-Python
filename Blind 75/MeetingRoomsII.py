# LeetCode 253
# https://leetcode.com/problems/meeting-rooms-ii/
# Overlapping Intervals
# Solution Link(video) https://www.youtube.com/watch?v=FdzJmTCVyJU&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=38

def minMeetingRooms(intervals):
    '''
    We are given a list of meetings that has start and end time of meeting. We need to return the minimum number of rooms required for hosting the meetings without overlapping
    '''
    # We create a start and end array in sorted order
    start = sorted([i.start for i in intervals])
    end = sorted([i.end for i in intervals])

    # We need pointers to start and end array
    s,e = 0,0

    # We need res as our answer and count to count the number of meetings currently happening
    res, count = 0 # res is the maximum number of meetings currently happening that is our answer
    while s < len(intervals):
        # If the start time is less than end time, then a new meeting has started. So we increment count by 1 and move to next start time
        if start[s] < end[e]:
            count += 1
            s += 1
        # If that is not the case, then a meeting has ended, so we decrement count by 1 and move to next end time
        else:
            count -= 1
            e += 1
        # We need to set the maximum of count we got so far as res
        res = max(res,count)
    # We return res as answer
    return res