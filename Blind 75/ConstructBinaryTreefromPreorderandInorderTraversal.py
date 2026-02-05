# LeetCode 105
# https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/description/
# Trees
# Solution Link(video) https://www.youtube.com/watch?v=ihj4IQGZ2zc&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=65

def buildTree(self,preorder,inorder):
    if not preorder or not inorder:
        return None
    root = TreeNode(preorder[0])
    mid = inorder.index(preorder[0])
    root.left = self.buildTree(preorder[1:mid+1],inorder[:mid])
    root.right = self.buildTree(preorder[mid+1:],inorder[mid+1:])
    return root