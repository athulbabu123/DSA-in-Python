# CodeVita
'''
Question 3 - Staircase Problem (Asked in TCS Codevita 2019, August)

There are n stairs, a person standing at the bottom wants to reach the top. The person can climb either 1 stair
or 2 stairs at a time.

Count the number of ways, the person can reach the top.
'''

def numberOfWays(n):
    dp = [0] * (n+1)
    dp[0] = 1
    dp[1] = 2
    for i in range(2,n):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n-1]

n = 4
print(numberOfWays(n))