# LeetCode 78
# https://leetcode.com/problems/subsets/description/
def subsets(nums):
    n = len(nums)
    res, sol = [], [] # Set res and sol to empty list in the beginning. res is the answer and sol is like the partial answer at each call

    def backtrack(i):
        if i == n:
            res.append(sol[:]) # We append a copy of sol to res, if we do res.append(sol), it will append a reference to sol
            return
        
        # We have 2 ways to traverse or recursively pick
        # Way 1 : Don't pick the element(nums[i]) path
        # Here we just move on with the next index
        backtrack(i+1)

        # Way 2 : Pick the element(nums[i]) path
        # Here we append the element to sol, call this function for next index, and in the end, we undo the decision
        sol.append(nums[i])
        backtrack(i+1)
        sol.pop()


    # We start with index 0
    backtrack(0)
    # After the recursive call, just return the res
    return res

    # Time : O(2^n)
    # Space : O(n)