# LeetCode 572
# https://leetcode.com/problems/subtree-of-another-tree/description/
def isSubtree(root,subRoot):
    def isSame(p,q):
        if not p and not q:
            return True
        if (p and not q) or (not p and q):
            return False
        if p.val != q.val:
            return False
        return isSame(p.left,q.left) and isSame(p.right,q.right)
    
    def has_subtree(root):
        if not root:
            return False
        if isSame(root,subRoot):
            return True
        return has_subtree(root.left) or has_subtree(root.right)
    return has_subtree(root)