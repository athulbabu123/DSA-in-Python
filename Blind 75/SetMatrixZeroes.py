# LeetCode 73
# https://leetcode.com/problems/set-matrix-zeroes/description/
# Matrix
# Solution Link(video) https://www.youtube.com/watch?v=T41rL0L3Pnw&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=45

def setZeroes(matrix):
    rows, cols = len(matrix), len(matrix[0])
    rowZero = False

    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == 0:
                matrix[0][c] = 0
                if r > 0:
                    matrix[r][0] = 0
                else:
                    rowZero = True
    for r in range(1,rows):
        for c in range(1,cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0
    if matrix[0][0] == 0:
        for r in range(rows):
            matrix[r][0] = 0
    if rowZero:
        for c in range(cols):
            matrix[0][c] = 0