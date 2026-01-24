# LeetCode 1584
# https://leetcode.com/problems/min-cost-to-connect-all-points/description/
import heapq
def minCostConnectPoints(points):
    # Prim's Algorithm

    n = len(points)

    seen = set()
    min_heap = [(0,0)]
    total_cost = 0

    while len(seen) < n:
        dist, i = heapq.heappop(min_heap)
        if i in seen:
            continue
        seen.add(i)
        total_cost += dist
        xi, yi = points[i]

        for j in range(n):
            if j not in seen:
                xj, yj = points[j]
                nei_dist = abs(xi-xj) + abs(yi-yj)
                heapq.heappush(min_heap,(nei_dist,j))
    
    return total_cost

    # Time : O(n^2 log(n)) -> O(E log(E))
    # Space : O(n^2)
