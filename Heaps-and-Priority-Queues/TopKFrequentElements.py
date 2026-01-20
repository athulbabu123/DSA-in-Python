# LeetCode 347
# https://leetcode.com/problems/top-k-frequent-elements/
from collections import Counter
import heapq
def topKFrequent(nums,k):
    counter = Counter(nums)
    heap = []

    for key, val in counter.items():
        if len(heap) < k:
            heapq.heappush(heap,(val,key))
        else:
            heapq.heappushpop(heap,(val,key))
    return [h[1] for h in heap]

# Alternate approach
def topKFrequent(nums,k):
    n = len(nums)
    counter = Counter(nums)
    frequency = [0] * (n+1)

    for num, freq in counter.items():
        if frequency[freq] == 0:
            frequency[freq] = [num]
        else:
            frequency[freq].append(num)
    
    ans = []
    for i in range(n,-1,-1):
        if frequency[i] != 0:
            ans.extend(frequency[i])
        if len(ans) == k:
            break
    return ans