# LeetCode 230
# https://leetcode.com/problems/kth-smallest-element-in-a-bst/description/
def kthSmallest(root,k):
    in_order = []
    def in_order_traversal(root):
        if not root:
            return
        in_order_traversal(root.left)
        in_order.append(root.val)
        in_order_traversal(root.right)
    in_order_traversal(root)
    return in_order[k-1]

# Alternate Method
def kthSmallest(root,k):
    count = [0]
    ans = [0]

    def dfs(root):
        if not root:
            return
        dfs(root.left)
        if count[0] == 1:
            ans[0] = root.val
        
        count[0] -= 1
        if count[0] > 0:
            dfs(root.right)
    dfs(root)
    return ans[0]