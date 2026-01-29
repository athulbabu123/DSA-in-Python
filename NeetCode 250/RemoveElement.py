# LeetCode 27
# https://leetcode.com/problems/remove-element/
def removeElement(nums,val):
        left = 0
        right = len(nums) - 1
        while left < right:
            if nums[left] == val:
                while nums[right] == val: right -= 1
                nums[left], nums[right] = nums[right], nums[left]
                right -= 1
            left += 1
            
        return left

nums = [0,1,2,2,3,0,4,2]
val = 2
print(removeElement(nums,val))