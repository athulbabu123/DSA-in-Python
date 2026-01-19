# LeetCode 235
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
def lowestCommonAncestor(root,p,q):
    lca = [root]

    def search(root):
        if not root:
            return
        lca[0] = root

        if root is p or root is q:
            return
        elif p.val < root.val and q.val < root.val:
            search(root.left)
        elif p.val > root.val and q.val > root.val:
            search(root.right)
        else:
            return
    search(root)
    return lca[0]