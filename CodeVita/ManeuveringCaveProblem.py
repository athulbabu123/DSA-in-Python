# CodeVita
'''
Question 7 - Maneuvering a cave Problem (Asked in TCS Codevita 2020, October)

The task is to count all the possible paths from top left to bottom right of a m x n matrix with the constraints
that from each cell you can either move only to right or down.

Input:
First line consists of T test cases. First line of every test case consists of N and M, denoting the number of
rows and number of columns respectively.

Output:
Single line output i.e count of all the possible paths from top left to bottom right of a m x n matrix ..

Constraints:
1 <= T <= 100
1 <= N <= 100
1 <= M <= 100

Example:

Input:      Output:
2           6
3 3          4
4 2

'''
def caveProblem(m,n):
    dp = []
    for _ in range(m):
        dp.append([0] * n)
    
    dp[0][0] = 1

    for i in range(m):
        for j in range(n):
            if i == j == 0:
                continue
            val = 0
            if i > 0:
                val += dp[i-1][j]
            if j > 0:
                val += dp[i][j-1]
            dp[i][j] = val
        
    return dp[m-1][n-1]

m = 4
n = 2
print(caveProblem(m,n))