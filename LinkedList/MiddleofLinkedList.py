# LeetCode 876
# https://leetcode.com/problems/middle-of-the-linked-list/description/
def middleNode(head):
    dummy = ListNode()
    dummy.next = head
    curr = dummy

    n = 0
    while curr:
        curr = curr.next
        n += 1
    
    if n % 2 == 0:
        mid = (n//2)+1
    else:
        mid = (n+1)//2

    curr = dummy
    while mid > 1:
        curr = curr.next

    dummy.next = curr
    return dummy.next