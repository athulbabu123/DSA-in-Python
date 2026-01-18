# LeetCode 101
# https://leetcode.com/problems/symmetric-tree/submissions/1888857285/
def isSymmetric(root):
    def same(root1,root2):
        if not root1 and not root2:
            return True
        if not root1 or not root2:
            return False
        if root1.val != root2.val:
            return False
        return same(root1.left,root2.right) and same(root1.right,root2.left)
    return same(root,root)