# LeetCode 746
# https://leetcode.com/problems/min-cost-climbing-stairs/description/
def minCostClimbingStairs(cost):
    n = len(cost)
    # Bottom Up with Constant Space
    prev, curr = 0, 0

    for i in range(2,n+1):
        prev, cur = cur, min(cost[i-2] + prev, cost[i-1] + cur)
    return cur

    # Time : O(n)
    # Space : O(1)