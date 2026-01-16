# LeetCode 2807
# https://leetcode.com/problems/insert-greatest-common-divisors-in-linked-list/description/
from math import gcd
def insertGreatestCommonDivisors(head):
    curr = head

    while curr and curr.next:
        gcd = math.gcd(curr.val,curr.next.val)
        node = ListNode(gcd)
        temp = curr.next
        curr.next = node
        node.next = temp
        curr = temp

    return head