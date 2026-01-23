# LeetCode 77
# https://leetcode.com/problems/combinations/description/
def combine(n,k):
    ans, sol = [],[]

    def backtrack(n):
        if len(sol) == k:
            ans.append(sol[:])
            return
        
        for i in range(n,0,-1):
            sol.append(i)
            backtrack(i-1)
            sol.pop()
    backtrack(n)
    return ans

# Modified version
def combine(n,k):
    ans, sol = [],[]

    def backtrack(x):
        if len(sol) == k:
            ans.append(sol[:])
            return
        
        left = x
        still_need = k - len(sol)
        if left > still_need:
            backtrack(x-1)

        sol.append(x)
        backtrack(x-1)
        sol.pop()
    backtrack(n)
    return ans

    # Time : O(nCk) - n choose k (combination)
    # Space : O(n)