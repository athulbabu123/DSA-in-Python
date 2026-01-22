# LeetCode 46
# https://leetcode.com/problems/permutations/description/
def permute(nums):
    # Get length of nums
    n = len(nums)

    # Set ans(res), sol to empty list
    ans, sol = [],[]

    # Define a backtrack(recursive) function
    def backtrack():
        # If we hit the base case, that is, when length of sol is equal to length of the array(nums)
        if len(sol) == n:
            # Append a copy of sol to ans
            ans.append(sol[:])
            return
        
        # Iterate through each element
        for x in nums:
            # If that element is not in the sol, then we need to go in that path
            if x not in sol:
                # If we go this path, we append it to sol
                sol.append(x)
                # We recursively go the path until base case is hit
                backtrack()
                # When base case is hit, we need to backtrack to get the other solutions, so we pop the element from sol
                sol.pop()

    # Call the backtrack() function
    backtrack()
    # Return the ans list
    return ans

    # Time : O(n!)
    # Space : O(n)