# LeetCode 74
# https://leetcode.com/problems/search-a-2d-matrix/description/
def searchMatrix(matrix,target):
    m = len(matrix)
    n = len(matrix[0])
    t = m * n
    l = 0
    r = t - 1

    while l <= r:
        m = l + ((r-l) // 2)
        i = m // n
        j = m % n
        if target > matrix[i][j]:
            l = m + 1
        elif target < matrix[i][j]:
            r = m - 1
        else:
            return True
    return False
