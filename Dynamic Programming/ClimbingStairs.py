# LeetCode 70
# http://leetcode.com/problems/climbing-stairs/description/
def climbStairs(n):
    # This is similar to fibonacci problem
    if n == 1: return 1
    if n == 2: return 2
    prev, cur = 1, 2
    for i in range(2,n):
        prev, cur = cur, prev + cur
    return cur

    # Time : O(n)
    # Space : O(1)