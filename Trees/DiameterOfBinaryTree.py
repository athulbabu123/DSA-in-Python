# LeetCode 543
# https://leetcode.com/problems/diameter-of-binary-tree/description/
def diameterOfBinaryTree(root):
    max_d = [0] # We are using a list to make it a global variable and we don't want it to be local to each node

    # define a function to calculate height of a node
    def height(node):
        if not node:
            return 0
        
        left_height = height(node.left)
        right_height = height(node.right)

        # Calculate diameter
        d = left_height + right_height

        # If it is greater than max_d, set max_d equal to d
        max_d[0] = max(max_d,d)

        return 1 + max(left_height,right_height)
    
    height(root)
    return max_d