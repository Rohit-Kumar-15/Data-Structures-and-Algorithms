def mergesortedlist(Node, list1, list2):
    dummy = Node()
    tail = dummy

    while list1 and list2:
        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next

        tail = tail.next

    if list1:
        tail.next = list1
    else:
        tail.next = list2

    return dummy.next

"""
Time Complexity = O(m+n)
Space Complexity = O(1)
"""