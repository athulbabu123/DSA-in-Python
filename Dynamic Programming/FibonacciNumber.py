# LeetCode 509
# https://leetcode.com/problems/fibonacci-number/description/
def fib(n):
    # Top Down DP - Memoization
    # We have a memo to store the function return values
    memo = {0:0,1:1}

    # We need a helper function
    def f(x):
        if x in memo:
            return memo[x]
        else:
            memo[x] = memo[x-1] + memo[x-2]
            return memo[x]
    return f(n)


def fib(n):
    # Bottom Up DP - Tabulation
    # We use an array and build from 0 to n
    # We handle the base cases
    if n == 0: return 0
    if n == 1: return 1
    dp = [0] * (n+1)
    dp[0] = 0
    dp[1] = 1
    for i in range(2,n+1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

def fib(n):
    # Bottom Up DP with constant space
    # We handle base cases
    if n == 0: return 0
    if n == 1: return 1
    # We use prev and cur to store the previous and current value
    # We iterate through the loop and update prev and cur at the same time
    for i in range(2,n+1):
        prev, cur = cur, prev+cur
    return cur

def fib(n):
    # Another approach using mathematical equation
    golden_ratio = (1 + (5 ** 0.5)) / 2
    return int(round((golden_ratio ** n) / (5 ** 0.5)))