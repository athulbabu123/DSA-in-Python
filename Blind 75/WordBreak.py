# LeetCode 139
# https://leetcode.com/problems/word-break/description/
# Dynamic Programming

def wordBreak(s,wordDict):
    # Here we use bottom up DP approach
    # We need a dp array to store the results
    dp = [False] * (len(s)+1)
    dp[len(s)] = True # This is our base case
    # We iterate through each letter in string s from backwards.
    # If the substring from i to len(s) has length equal to a word in the wordDict, then we can compare them.
    # If they are equal, we can set the dp[i] to be the case of dp at (i+ len(word).
    # We are scanning backwards the string and if a sequence can be break down into a word in word dict, we set value at dp[i] as dp[i+len(word)]. This is because, we set our base case as True - dp[len(s)] = True
    # If we can break down a sequence into a word, we set that position to dp[i+len(word)]. If it is true, then dp[i] will be true, else false. As we move towards the end of string, if we get to break the string into words in word dict, then dp[0] will be true. Just return that
    for i in range(len(s)-1,-1,-1): # We are going backwards in string s
        for word in wordDict: # We try to break into any of the word in word dict
            if (i+len(word)) <= len(s) and s[i:len(s)] == word: # The first condition is to check whether the substring has enough characters to be compared with the word. The second condition is actually checking if the substring from the ith index till the length of word is equal(if word has a length of 3, then it is bascially comparing the 3 letters from i are same as the characters in the word)
                dp[i] = dp[i+len(word)] # If they are same, then look in the dp array at i+len(word) index. For the first word, it will be dp[len(s)] which is set to True as base case. For subsequent cases, it will tlel whether we were able to break down the sequence after the (i+len(word)) to one of the words in word dict. So if that is True, we set dp[i] to be True. Else it will remain False.
            if dp[i]: # If we were able to break down the sequence with one word, then there is no need to check for other words in word dict and we can break the loop and look for other index i
                break
    return dp[0] # This will have the final answer that whether we were able to break down the string into words of word dict or not