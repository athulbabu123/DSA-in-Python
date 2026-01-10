# LeetCode 11
# https://leetcode.com/problems/container-with-most-water/
def maxArea(height):
    l = 0
    r = len(height) - 1
    capacity = 0

    while l < r:
        h = min(height[l],height[r])
        length = r - l
        newCapacity = h * length
        capacity = max(capacity,newCapacity)

        if height[l] < height[r]:
            l += 1
        else:
            r -= 1
    return capacity
height = [8,7,2,1]
print(maxArea(height))