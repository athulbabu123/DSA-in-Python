# LeetCode 19
# https://leetcode.com/problems/remove-nth-node-from-end-of-list/description/
def removeNthFromEnd(head,n):
    dummy = ListNode()
    dummy.next = head
    behind = ahead = dummy

    for _ in range(n+1):
        ahead = ahead.next

    while ahead:
        behind = behind.next
        ahead = ahead.next

    behind.next = behind.next.next

    return dummy.next