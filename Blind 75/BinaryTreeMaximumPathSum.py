# LeetCode 124
# https://leetcode.com/problems/binary-tree-maximum-path-sum/description/
# Trees
# Solution Link(video) https://www.youtube.com/watch?v=Hr5cWUld4vU&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=61

def maxPathSum(root):
    res = [root.val]

    def dfs(node):
        if not node: return 0

        leftMax = dfs(node.left)
        rightMax = dfs(node.right)
        leftMax = max(leftMax,0)
        rightMax = max(rightMax,0)

        res[0] = max(res[0],node.val+leftMax+rightMax)
        return node.val + max(leftMax,rightMax)
    
    dfs(root)
    return res[0]