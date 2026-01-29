# LeetCode 190
# https://leetcode.com/problems/reverse-bits/description/
# Bit Manipulation

def reverseBits(n):
    # We are going to use bit manipulation for this problem
    # We need to get the last bit of number and add it as the first bit
    # We get the last bit by right shifting 0 time, second last bit by right shifting 1 time, and so on
    # We set res to 0 initially
    for i in range(32): # Since there are 32 bits
        bit = (n>>i) & 1 # When we do AND with 1, if it is 0, we get 0 else we get 1
        # Now we need to add this to our res
        # We do that by using OR operation
        # Inorder to put it in correct bit position, we use left shift. We left shift (31-i) times for ith bit
        res = res | (bit<<(31-i))
    # In the end, return the res
    return res