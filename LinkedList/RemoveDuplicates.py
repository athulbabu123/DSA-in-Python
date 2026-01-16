# LeetCode 83
# https://leetcode.com/problems/remove-duplicates-from-sorted-list/
def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
    curr = head
    while curr:
        while curr.next and curr.val == curr.next.val:
            curr.next = curr.next.next
        curr = curr.next
    return head