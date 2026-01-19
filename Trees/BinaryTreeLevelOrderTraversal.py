# LeetCode 102
# https://leetcode.com/problems/binary-tree-level-order-traversal/description/
from collections import deque
def levelOrder(root):
    if not root:
        return None
    
    q = deque()
    ans = []
    q.append(root)

    while q:
        level = []
        n = len(q)
        for i in range(n):
            node = q.popleft()
            level.append(node.val)

            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        ans.append(level)
    return ans