# LeetCode 1448
# https://leetcode.com/problems/count-good-nodes-in-binary-tree/
def goodNodes(root):
    good_nodes = 0
    stk = [(root,float('-inf'))]

    while stk:
        node, largest = stk.pop()

        if node.val >= largest:
            good_nodes += 1
        largest = max(largest,node.val)

        if node.right: stk.append((node.right,largest))
        if node.left: stk.append((node.left,largest))
    return good_nodes