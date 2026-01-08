# LeetCode 121
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/description/
def maxProfit(prices):
    maxProfit = 0
    minPrice = float('inf')
    for i in range(len(prices)):
        if prices[i] < minPrice:
            minPrice = prices[i]
        else:
            if prices[i] - minPrice > maxProfit:
                maxProfit = prices[i] - minPrice
    return maxProfit

prices = [7,1,5,3,6,4]
print(maxProfit(prices))