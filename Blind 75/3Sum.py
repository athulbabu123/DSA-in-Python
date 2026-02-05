# LeetCode 15
# https://leetcode.com/problems/3sum/description/
# Two Pointer
# Solution Link(video) https://www.youtube.com/watch?v=TBePcj8DgxM

def threeSum(nums):
    # We are going to iterate over each element and find the triplets that add to 0
    # Initially our ans will be an empty list
    ans = []
    # For simplicity, we set n = length of array
    n = len(nums)
    # The question is asking for the triplets and not any indices. So it is perfectly fine to sort the array and this makes our approach of binary search work well here
    # Sort the array
    nums.sort()

    # We start from 0 and go till n-1
    for i in range(n):
        # If the ith element is a postive number, then we know that the array is sorted, so numbers after this number will all be positive and we are not going to get a sum of 0, so we break from the loop
        if nums[i] > 0:
            break

        # We also don't want duplicate triplets even though there may exist duplicate values in the array
        # We are checking if the current element is same as previous element and we only need to check this for the 2nd element onwards, that's why we use i > 0. If that is the case, then we don't want to process this element, we already found the triplets for this elements, so skip this iteration
        if i > 0 and nums[i] == nums[i-1]:
            continue
        # Now set low and high to point to the next and last element in the array
        low, high = i+1, n-1
        while low < high: # While the low and high are not same
            # Calculate sum of element at i, element at low, and element at high
            summ = nums[i] + nums[low] + nums[high]
            # If the summ > 0, then we need to reduce our sum, so we decrement high by 1
            if summ > 0:
                high -= 1
            # If the summ < 0, then we need to increase our sum, so we increment low by 1
            elif summ < 0:
                low += 1
            # If these two are not the case, then summ = 0.
            # So we append the list of elements at i,low, and high positions to the ans
            else:
                ans.append([nums[i],nums[low],nums[high]])
                # We need to increment low and decrement high
                # But if the element at low is same as element at low - w, we don't want that. So we increment low till we get a new number
                while low < high and nums[low] == nums[low-1]:
                    low += 1
                # Similary for high also, we decrement till we get a new number
                while low < high and nums[high] == nums[high+1]:
                    high -= 1
                # In both cases, we need to make sure that they never cross that's why we have low < high condition in both of it
    # After the while loop, we will have the list of triplets in ans. Return the ans
    return ans