# LeetCode 22
# https://leetcode.com/problems/generate-parentheses/description/
def generateParentheses(n):
    ans, sol = [],[]

    def backtrack(openn, close):
        if len(sol) == 2*n:
            ans.append(''.join(sol))
            return
        
        if openn < n:
            sol.append('(')
            backtrack(openn+1,close)
            sol.pop()
        
        if openn > close:
            sol.append(')')
            backtrack(openn,close+1)
            sol.pop()
        
    backtrack(0,0)
    return ans

    # Time : O(2^n)
    # Space : O(n)