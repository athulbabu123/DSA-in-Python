# LeetCode 206
# https://leetcode.com/problems/reverse-linked-list/submissions/1886801138/
def reverseList(head):
    curr = head
    prev = None

    while curr:
        temp = curr.next
        curr.next = prev
        prev = curr
        curr = temp
    return prev