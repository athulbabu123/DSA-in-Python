# LeetCode 973
# https://leetcode.com/problems/k-closest-points-to-origin/
import heapq
def kClosest(points,k):
    heap = []

    for x,y in points:
        d = x**2 + y**2
        if len(heap) < k:
            heapq.heappush(heap,(-d,x,y))
        else:
            heapq.heappushpop(heap,(-d,x,y))
    return [(x,y) for d,x,y in heap]