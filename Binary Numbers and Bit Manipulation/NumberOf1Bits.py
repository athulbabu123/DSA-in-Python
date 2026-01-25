# LeetCode 191
# https://leetcode.com/problems/number-of-1-bits/description/
def hammingWeight(n):
    ans = 0
    while n != 0:
        ans += 1
        n = n & (n-1)
    return ans

    # Time : O(Bits)
    # Space : O(1)