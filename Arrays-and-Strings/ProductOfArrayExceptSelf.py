# LeetCode 238
# https://leetcode.com/problems/product-of-array-except-self/description/
def productExceptSelf(nums):
    l_mult = 1
    r_mult = 1
    n = len(nums)
    l_arr = [0] * n
    r_arr = [0] * n

    for i in range(n):
        j = -i - 1
        l_arr[i] = l_mult
        r_arr[j] = r_mult
        l_mult *= nums[i]
        r_mult *= nums[j]
    return [l*r for l,r in zip(l_arr,r_arr)]

nums = [1,2,3,4]
print(productExceptSelf(nums))