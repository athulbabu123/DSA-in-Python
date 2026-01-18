# LeetCode 100
# https://leetcode.com/problems/same-tree/description/
def isSameTree(p,q):
    # Define a function to check if two nodes are same
    def isSame(p,q):
        if not p and not q:
            return True
        # if one exists and the other doesn't, then return false
        if (p and not q) or (not p and q):
            return False
        # if their values are not equal, return false
        if p.val != q.val:
            return False
        # now we need to check the left and right child
        return isSame(p.left,q.left) and isSame(p.right,q.right)
    return isSame(p,q)