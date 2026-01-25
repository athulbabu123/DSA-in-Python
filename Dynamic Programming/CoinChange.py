# LeetCode 322
# https://leetcode.com/problems/coin-change/description/
def coinChange(coins,amount):
    # We sort the coins array
    coins.sort()

    # We define the dp array
    dp = [0] * (amount+1)

    for i in range(1,amount):
        # Set minn to infinity
        minn = float('inf')

        # We are trying to find if we can get the amount using the coins in coins array
        for coin in coins:
            diff = i - coin
            # If the difference is negative, we are using a coinf greater than the amount, and it is not going to get that amount
            if diff < 0:
                break
            # If it is not, then set minn to the minimum of minn and the coins needed for the diff + 1. the 1 is coming from the coin we already used for getting the diff
            minn = min(minn,dp[diff] + 1)
        dp[i] = minn

    # If we were able to get that amount, return the coins needed, else return -1
    if dp[amount] < float('inf'):
        return dp[amount]
    else:
        return -1
    
        # Time : O(coins * amount)
        # Space : O(amount)