# LeetCode 1143
# https://leetcode.com/problems/longest-common-subsequence/

def longestCommonSubsequence(text1,text2):
    # We use bottom up DP approach for this probelm
    # For that we need a dp array
    # Get the length of text1 and text2
    # Create a dp array of (m+1)*(n+1) size where m is the lenght of text1 and n is the size of text2
    m,n = len(text1), len(text2)
    dp = [[0] * (n+1) for _ in range(m+1)] # Initialise all elements to 0
    for i in range(1,m+1): # i is for text1
        for j in range(1,n+1): # j is for text2
            if text1[i-1] == text2[j-1]: # If they are equal add 1 to the dp[i-1][j-1]
                dp[i][j] = 1 + dp[i-1][j-1] # dp[i-1][j-1] will be the length of longest common subsequence we got so far
            else:
                dp[i][j] = max(dp[i-1][j],dp[i][j-1])
    # The length of longest common subsequence will be at dp[m][n], return that as answer
    return dp[m][n]