# LeetCode 128
# https://leetcode.com/problems/longest-consecutive-sequence/description/
# HashSets
# Solution Link(video) https://www.youtube.com/watch?v=joIEdeOGqjQ

def longestConsecutive(nums):
    # We need to return the length of longest consecutive sequence in nums array irrespective of the order.
    # Since nums may contain duplicate elements and we need a constant look up for an element, we use a hashset.
    s = set(nums)
    # We also set the length of longest consecutive sequence as 0 initially
    longest = 0
    # We iterate through each number in the hashset. There is 2 possibility, we can go decreasing order like if the number is 4, we can have the sequence, 4,3,2,1,0,... that is in the decreasing direction or we can the sequence 4,5,6,7,... that is in the increasing direction. We go only increasing direction. So in order to get the length of longest sequence and to not double count the same sequence, we only start from the number that is starting the sequence. For example, if the nums = [3,2,1,4], we don't want to start from 3, since it is not the starting of the sequence. The starting of the sequence is 1. But how can we know that? Simple. If the number-1 is in the hashset, then there is a possibility that number-1 could be starting the sequence. In this example 3-1=2 is in the set, so it could be starting the sequence. But we need to make sure that is the case. So we do that again, is 2-1 in the set. Yes 2-1=1 is in the set. So we again check is 1-1 in the set. No, 1-1=0 is not in the set. So it is starting the sequence. So we only care about 1 and don't check for sequence from 3 and 2 but from 1 only. Also we don't check for sequence from 4 since 4-1=3 is in the set. And how long do we need to check for the sequence. Simple again. Till the next number that number+1 is in the set. We go as long as number+1 is in the set. So we start from 1, we check is 1+1 is in the set. Yes, 1+1=2 is in the set. Now we check is 2+1 is in the set. Yes, 2+1=3 is in the set. Now we check is 3+1 is in the set. Yes, 3+1=4 is in the set. We check is 4+1 is in the set. No, 4+1=5 is not in the check. We increment the length in each iteration and when this condition(is next number in set) becomes false, we set longest as longest and the length of current sequence. After iterating all elements in s, we return the length of longest consecutive sequence.
    for num in nums:
        if num-1 not in s:
            next_num = num+1
            length = 1
            while next_num in s:
                length += 1
                next_num += 1
            longest = max(longest,length)
    return longest