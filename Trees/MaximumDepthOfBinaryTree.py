# LeetCode 104
# https://leetcode.com/problems/maximum-depth-of-binary-tree/
def maxDepth(root):
    if not root:
        return 0
    left = self.maxDepth(root.left)
    right = self.maxDepth(root.right)

    return 1 + max(left,right)