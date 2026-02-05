# LeetCode 11
# https://leetcode.com/problems/container-with-most-water/description/
# Two Pointers
# Solution Link(video) https://www.youtube.com/watch?v=Y_4_or0Sc7I

def maxArea(height):
    # We use two pointers left and right
    # We iterate till left = right
    # For each left and right value, we calculate area and set max area if it is greater than max area
    # Initially set left, right and capacity
    left = 0
    right = len(height) - 1
    capactiy = 0

    while left < right:
        # We find the minimum height and the distance(length) between them
        # The height will be minimum of left and right heights
        h = min(height[left],height[right])
        # The length will be right - left
        length = right - left
        # Calcualate new capacity
        newCapacity = h * length
        # Set capacity
        capactiy = max(capactiy,newCapacity)
        # If the left height is smaller, we tend to move to right, else left
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    # In the end, return the capacity
    return capactiy