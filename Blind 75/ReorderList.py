# LeetCode 143
# https://leetcode.com/problems/reorder-list/
# Linked List
# Solution Link(video) https://www.youtube.com/watch?v=S5bfdUTrKLM&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=44

def reorderList(head):
    # We use slow and fast pointer to get the half point of list
    slow = head
    fast = head.next

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    
    # We set second as slow.next and we set slow.next to be None
    second = slow.next
    prev = slow.next = None # prev is also set None

    while second: # In this loop, we are reversing the direction of arrows.
        tmp = second.next
        second.next = prev
        prev = second
        second = tmp
    
    first, second = head, prev
    while second: # In this loop, we are reordering the nodes.
        tmp1, tmp2 = first.next,second.next
        first.next = second
        second.next = tmp1
        first, second = tmp1,tmp2
