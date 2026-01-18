# LeetCode 110
# https://leetcode.com/problems/balanced-binary-tree/description/
def isBalanced(root):
    # Set balanced = True
    balanced = [True]

    # define a function to find the height of a node
    def height(node):
        if not node:
            return 0
        
        left_height = height(node.left)
        if balanced[0] is False:
            return 0
        
        right_height = height(node.right)

        # If their difference is greater than 1, set balance[0] = False
        if abs(left_height - right_height) > 1:
            balanced[0] = False
            return 0
        
        return 1 + max(left_height,right_height)
    
    height(root)
    return balanced[0]
