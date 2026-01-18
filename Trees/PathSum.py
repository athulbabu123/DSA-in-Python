# LeetCode 112
# https://leetcode.com/problems/path-sum/
def hasPathSum(root,targetSum):
    def hasSum(root,cur_sum):
        if not root:
            return False
        cur_sum += root.val

        if not root.left and not root.right:
            return cur_sum == targetSum
        
        return hasSum(root.left,cur_sum) or hasSum(root.right,cur_sum)
    return hasSum(root,0)