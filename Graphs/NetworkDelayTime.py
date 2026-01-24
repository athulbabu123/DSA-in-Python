# LeetCode 743
# https://leetcode.com/problems/network-delay-time/description/
from collections import defaultdict
import heapq
def networkDelayTime(times,n,k):
    # Turn the times into an adjacency list
    graph = defaultdict(list)

    for u,v,time in times:
        graph[u].append((v,time))

    min_times = {}
    min_heap = [(0,k)]

    while min_heap:
        time_k_to_i, i = heapq.heappop(min_heap)
        if i in min_times:
            continue

        min_times[i] = time_k_to_i
        for nei, nei_time in graph[i]:
            if nei not in min_times:
                heapq.heappush(min_heap,(time_k_to_i+nei_time,nei))
    
    if len(min_times) == n:
        return max(min_times.values())
    else:
        return -1