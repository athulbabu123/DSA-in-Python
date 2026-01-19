# LeetCode 530
# https://leetcode.com/problems/minimum-absolute-difference-in-bst/description/
def getMinimumDifference(root):
    minDiff = [float('inf')]
    prev = [None]

    def dfs(node):
        if not node:
            return
        dfs(node.left)

        if prev[0] is not None:
            diff = abs(node.val-prev[0])
            minDiff[0] = min(minDiff[0],diff)
        prev[0] = node.val

        dfs(node.right)
    dfs(root)
    return minDiff[0]