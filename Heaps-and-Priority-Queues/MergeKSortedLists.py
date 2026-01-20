# LeetCode 23
# https://leetcode.com/problems/merge-k-sorted-lists/description/
import heapq
def mergeKLists(lists):
    heap = []

    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap,(node.val,i,node))
    
    D = ListNode()
    cur = D

    while heap:
        val, i, node = heapq.heappop(heap)
        cur.next = node
        cur = node
        node = node.next
        if node:
            heapq.heappush(heap,(node.val,i,node))

    return D.next