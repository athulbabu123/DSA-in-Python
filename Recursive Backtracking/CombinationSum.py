# LeetCode 39
# https://leetcode.com/problems/combination-sum/description/
def combinationSum(candidates,target):
    n = len(candidates)
    ans, sol = [],[]

    def backtrack(i,cur_sum):
        if cur_sum == target:
            ans.append(sol[:])
            return
        
        if cur_sum > target or i == n:
            return
        
        backtrack(i+1,cur_sum)

        sol.append(candidates[i])
        backtrack(i,cur_sum+candidates[i])
        sol.pop()
    
    backtrack(0,0)
    return ans

    # Time : O(n**t)
    # Space : O(n)