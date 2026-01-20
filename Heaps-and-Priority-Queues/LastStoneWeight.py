# LeetCode 1046
# https://leetcode.com/problems/last-stone-weight/description/
import heapq
def lastStoneWeight(stones):
    # First we are negating the elements of stones since we want a max heap
    for i in range(len(stones)):
        stones[i] = -stones[i]
    
    # heapify the stones
    heapq.heapify(stones)

    # while we have more than 2 elements in the heap
    while len(stones) > 1:
        # pop the largest element
        largest = heapq.heappop(stones)
        # pop the second largest element
        second_largest = heapq.heappop(stones)

        # if they are not equal, add their difference to the heap
        if largest != second_largest:
            heapq.heappush(stones,largest-second_largest)
        
    # if one element is remaining in the heap, return it else return 0
    if len(stones) == 1:
        return -heapq.heappop(stones)
    else:
        return 0