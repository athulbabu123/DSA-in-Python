# LeetCode 637
# https://leetcode.com/problems/average-of-levels-in-binary-tree/description/
from collections import deque
def averageOfLevels(root):
    if not root:
        return []
    q = deque()
    q.append(root)
    ans = []

    while q:
        level = []
        n = len(q)
        for i in range(n):
            node = q.popleft()
            level.append(node.val)

            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        avg = sum(level) / n
        ans.append(avg)
    return ans