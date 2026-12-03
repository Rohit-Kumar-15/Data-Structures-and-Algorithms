def removeNthFromEnd(self, head, n, ListNode):
    dummy = ListNode(0)
    dummy.next = head

    fast = dummy
    slow = dummy

    for i in range(n):
        fast = fast.next

    while fast.next:
        fast = fast.next
        slow = slow.next

    slow.next = slow.next.next

    return dummy.next


"""
Time Complexity: O(1)
Space Complexity: O(1)
"""