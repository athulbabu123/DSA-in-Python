# LeetCode 39
# https://leetcode.com/problems/combination-sum/
# Recursion 

def combinationSum(candidates,target):
    # So for this problem, we are using recursion. So we need to write a recursive function.
    # res is going to our answer. It is going to be a list of combinations that add up to the target. So we initialise it as an empty list
    res = []

    # Now we write our recursive function. We need to pass three things to the function. 1 - the current element we are at, that is, which all elements we can choose. 2 - the current combination that we have so far. 3 - the total sum we have so far.
    def dfs(index,currentCombination,totalSum):
        # As any recursive function, we need to write the base cases first.
        # So for this function, there is going to be 2 base cases.
        # 1 - if the totalSum = target. In this case, we need to add the combination to our result.
        if totalSum == target:
            res.append(currentCombination.copy()) # We cannot simply append the currentCombination as it is because we need it for calculating other combinations. That is, we are actually modifying the currentCombination, so before adding to the result, we need to make a copy of it
            # Now we can return from the recursive call(the function)
            return
        # 2 - if the index is at the last position or the totalSum > target. So if the index is at the last position, there are no more elements to choose. Also if the totalSum > target and the candidates are all positive numbers, there is no reason to choose rest of the candidates.
        if index >= len(candidates) or totalSum > target:
            return # So simply return from the recurive call(the function)
        # If the base cases are not hit, we have 2 options.
        # 1 - choose the element at candidates[index]
        # 2 - don't choose the element at candidates[index]
        # First option - choosing element at candidates[index]
        # We add the element at candidates[i] to the current combination
        currentCombination.append(candidates[index])
        # Now we need to call the function again. We can use the same element unlimited number of times, so the index doesn't change. However, since we added the element, the total will be total + candidates[i]
        # Call the function again with modified parameters
        dfs(index,currentCombination,totalSum+candidates[index])
        # Now when we return back from this function call, since we added an element, we need to pop it from the currentCombination
        currentCombination.pop()

        # Second option - not choosing element at candidates[index]
        # So in this case, the index changes to index+1, as we are not taking this index and we need to choose elements after this index. The currentCombination and total will be the same
        # Call the function with modified parameters
        dfs(index+1,currentCombination,totalSum)
    # Now we have written our function, we need to call it wih index at 0, currentCombination as an empty list since we haven't add any element to it, and totalSum will be 0, again since we don't have any elements in the currentCombination
    dfs(0,[],0)
    # After this function call, we will have answer at res. So return res
    return res

    # Time : O(n^t)
    # Space : O(n)