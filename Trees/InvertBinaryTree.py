# LeetCode 226
# https://leetcode.com/problems/invert-binary-tree/description/
def invertTree(root):
    # If root in None, return None
    if not root:
        return None
    
    # Swap left and right child
    root.left, root.right = root.right, root.left

    # Do it for left and right child
    self.invertTree(root.left)
    self.invertTree(root.right)

    return root