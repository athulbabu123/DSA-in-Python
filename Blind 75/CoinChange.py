# LeetCode 322
# https://leetcode.com/problems/coin-change/
# Dynamic Programming

def coinChange(coins,amount):
    # We are going to use bottom up DP approach
    # First sort the coins array
    coins.sort()
    # Make a dp array for tabulation
    dp = [0] * (amount+1)
    # Fill dp for each amount
    for amount in range(1,amount+1): # Since dp[0] = 0, we don't need to change that or modify it, so start from 1
        # Use minCoins to keep track of minimum number of coins
        minCoins = float('inf') # Set it to positive infinity initially
        for coin in coins: # Iterate through each coin to find the difference (how much more do we need)
            difference = amount - coin
            # If the difference is less than 0, then we know we already has sum that is greater than required amount and since this is sorted, there is no need in looping through rest of the coins, so we exit from the loop
            if difference < 0: break
            # If that is not the case, then we need to check if we have the number of coins needed to get the difference amount. We do that by looking the dp array. If it is the minimum, we set the minCoins to this.
            minCoins = min(minCoins,1 + dp[difference]) # We are adding 1 because we already used a coin to get this difference amount
        # After exiting from the loop, we set dp at amount to the minCoins required
        dp[amount] = minCoins
    # After iterating(setting the minimum number of coins for all amounts from 1 to required amount in the question.) Note : we already set the number of coins for 0 that is 0 itself. We check if we can get the required with the coins we have.
    # If we can get the required amount with the coins we have, then return the minimum number of coins to make that amount that is stored at dp[amount], else return -1
    if dp[amount] < float('inf'):
        return dp[amount]
    else:
        return -1