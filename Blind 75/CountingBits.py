# LeetCode 338
# https://leetcode.com/problems/counting-bits/description/
# Bit Manipulation

def countBits(n):
    # We need to return an array of size n+1 where array[i] = no of 1 bits of i
    # We use a helper funtion to get the count of 1 bits
    def noOfBits(n):
        ans = 0
        while n != 0:
            ans += 1
            n = n & (n-1)
        return ans
    
    # Create an array res of length (n+1)
    res = [0] * (n+1)
    # Iterate through the array and set the value
    for i in range(n+1):
        res[i] = noOfBits(i)
    # Return the res array
    return res