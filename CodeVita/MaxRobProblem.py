# CodeVita
'''
Question 4 - Houses Problem (Asked in TCS Codevita 2020, August)

There are n houses build in a line, each of which contains some value in it.

A thief is going to steal the maximal value of these houses, but he can't steal in two adjacent houses because
the owner of the stolen houses will tell his two neighbours left and right side.

What is the maximum stolen value?

Sample Input: vall = {6, 7, 1, 3, 8, 2, 5}
Sample Output: 20
'''

def rob(houses):
    n = len(houses)
    dp = [0] * n

    dp[0] = houses[0]
    dp[1] = houses[1]

    for i in range(2,n):
        if houses[i] + dp[i-2] > dp[i-1]:
            dp[i] = houses[i] + dp[i-2]
        else:
            dp[i] = dp[i-1]
    return dp[n-1]

houses = [6, 7, 1, 3, 8, 2, 5]
print(rob(houses))