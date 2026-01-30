# LeetCode 91
# https://leetcode.com/problems/decode-ways/description/
# Dynamic Programming

def numDecodings(s):
    # So we are given a string of numbers where each number is mapped to a character(A,B,C...). For example, 1 is A, 2 is B,..,25 is Y and 26 is Z.
    # We need to return in how many ways we can decode the strinf.
    # For example, the string "112" can be decoded as  [1,1,2], [1,12], [1,21], [11,2]. So we can decode it in 4 ways.
    # We use a recursive approach for this problem.
    # What are our base cases.
    # Well, first base case is if it is a "0", then we know there is no mapping for "0", so we return 0
    # Also, using recursion is not efficient, so we use a cache for this(DP)
    # If we are given an empty string, we need to return 1. So map len(s) with 1
    dp = {len(s) : 1}
    # Now we write the recursive function
    def dfs(i): # i is the index of string where we are currently pointing
        # If the solution to the sub problem is already in the cache, then we return that
        if i in dp:
            return dp[i]
        # Write our base case
        if s[i] == "0":
            return 0
        
        # Now we have 2 ways to do the recursive call. 1 - we can use the current single digit and call this function for the next digit
        res = dfs(i+1) # We are storing the answer in res
        # Also we can use the 2 digits from i, but there are some conditions
        # Condition 1: There should exist a next digit
        # Condition 2: The curret digit should be 1 or
        # Condition 3: If current digit is 2, then next digit should be between 0 and 6
        # Condition 1 and (condition 2 or 3) should be satisified to take the next digit
        if (i+1 < len(s) and (s[i] == "1" or s[i] == "2" and s[i+1] in "0123456")):
            # If this is the case, then we need to increase the number of ways to decode
            res += dfs(i+2)
        # In the end, we need to set dp at i to res
        dp[i] = res
        # Also we need to return res
        return res
    # Return the function for first digit
    return dfs(0)


# There is a bottom up DP approach
def numDecodings(s):
    dp = {len(s):1}
    for i in range(len(s)-1,-1,-1):
        if s[i] == "0":
            dp[i] = 0
        else:
            dp[i] = dp[i+1]
        if (i+1 < len(s) and (s[i] == "1" or s[i] == "2" and s[i+1] in "0123456")):
            dp[i] += dp[i+2]
    return dp[0]