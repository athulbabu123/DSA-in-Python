# LeetCode 121
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/description/
# Sliding Window - 2 Pointers
# Solution Link(video) https://www.youtube.com/watch?v=1pkOgXD63yU&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=2

def maxProfit(prices):
    # We are using the 2 pointer approach
    # Initially we set l = 0 and r = 1 - l is for buying and r is for selling price
    l, r = 0,1
    # We set max_profit to 0
    max_profit = 0
    while r < len(prices):
        # If the selling price is greater than buying price, then we made a profit. So calculate the profit and update max_profit it is greater than max_profit
        if prices[l] < prices[r]:
            profit = prices[r] - profit[l]
            max_profit = max(max_profit,profit)
        # If the buying price is greater than selling price or if there is a day we can buy for smaller price, we want to buy at that day, so we set l = r
        else:
            l = r
        r += 1
    return max_profit