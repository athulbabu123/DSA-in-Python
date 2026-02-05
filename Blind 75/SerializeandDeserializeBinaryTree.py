# LeetCode 297
# https://leetcode.com/problems/serialize-and-deserialize-binary-tree/description/
# Trees
# Solution Link(video) https://www.youtube.com/watch?v=u4JAi2JJhI8&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=63

def serialize(self, root):
    """Encodes a tree to a single string.
    
    :type root: TreeNode
    :rtype: str
    """
    res = []
    def dfs(node):
        if not node:
            res.append("N")
            return
        res.append(str(node.val))
        dfs(node.left)
        dfs(node.right)
    dfs(root)
    return ",".join(res)
    

def deserialize(self, data):
    """Decodes your encoded data to tree.
    
    :type data: str
    :rtype: TreeNode
    """
    vals = data.split(",")
    self.i = 0

    def dfs():
        if vals[self.i] == "N":
            self.i += 1
            return None
        node = TreeNode(int(vals[self.i]))
        self.i += 1
        node.left = dfs()
        node.right = dfs()
        return node
    return dfs()