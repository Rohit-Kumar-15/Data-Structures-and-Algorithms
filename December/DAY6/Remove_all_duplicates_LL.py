from December.DAY1.Singly_Linked_List import Node
def deleteDuplicates(self, head):
    dummy = Node(0)
    dummy.next = head
    prev = dummy
    curr = head

    while curr:
        if curr.next and curr.val == curr.next.val:
            while curr.next and curr.val == curr.next.val:
                curr = curr.next
            prev.next = curr.next

        else:
            prev = prev.next
        curr = curr.next

    return dummy.next