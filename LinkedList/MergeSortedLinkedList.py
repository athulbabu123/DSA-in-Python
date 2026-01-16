def mergeTwoLists(list1,list2):
    d = ListNode()
    curr = d

    while list1 and list2:
        if list1.val < list2.val:
            curr.next = list1
            curr = list1
            list1 = list1.next
        else:
            curr.next = list2
            curr = list2
            list2 = list2.next
    curr.next = list1 if list1 else list2

    return d.next