# LeetCode 238
# https://leetcode.com/problems/product-of-array-except-self/description/
# Arrays
# Solution Link(video) https://www.youtube.com/watch?v=bNvIQI2wAjk&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=5


# The below method uses extra memory space, so here is a better solution
def productExceptSelf(nums):
    # We initialise our result array with 1s
    res = [1] * (len(nums)) # This does not count as extra space as stated by the problem
    # We first find the prefix of each element and put it in the result array, not using extra space
    # Initialize prefix = 1
    prefix = 1
    for i in range(len(nums)):
        res[i] = prefix # Set the value of prefix to res[i]
        prefix *= nums[i] # We update prefix by mutliplying the current value
    # Similarly we do this for postfix also.
    # Initialize postfix = 1
    postfix = 1
    for i in range(len(nums)-1,-1,-1):
        res[i] *= postfix # We are multiplying whatever value was there at res[i] with the postifix value
        postfix *= nums[i] # We update postfix by multiplying the current value
    # Return the result array
    return res

# This method is easier to understand, but it uses extra memory so above solution is best in case of space complexity
def productExceptSelf(nums):
    n = len(nums)
    prefix = [nums[0]] * n
    postfix = [nums[n-1]] * n
    for i in range(1,n):
        prefix[i] = prefix[i-1] * nums[i]
        postfix[-i-1] = postfix[-i] * nums[-i-1]
    ans = []
    for j in range(n):
        if j == 0:
            ans.append((1 * postfix[j+1]))
        elif j == n-1:
            ans.append((prefix[j-1]) * 1)
        else:
            ans.append((prefix[j-1] * postfix[j+1]))
    return ans

nums = [1,2,3,4]
print(productExceptSelf(nums))

