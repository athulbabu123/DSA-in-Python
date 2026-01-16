def hasCycle(head):
    curr = head
    s = set()

    while curr:
        if curr in s:
            return True
        else:
            s.add(curr)
            curr = curr.next
    return False