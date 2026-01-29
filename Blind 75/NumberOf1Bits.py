# LeetCode 191
# https://leetcode.com/problems/number-of-1-bits/description/
# Bit Manipulation

def hammingWeight(n): # Hamming Weight basically means the number of 1 bits in the number
    # We use bit manipulation for this problem
    # We use logical AND(&) operator
    # When we do & n and (n-1) it is going to be zero, ultimately
    # So while n is not equal to 0, we increment ans by 1
    # Initially ans is set to 0
    while n != 0:
        ans += 1
        n = n & (n-1)
    # After the loop, return ans
    return ans