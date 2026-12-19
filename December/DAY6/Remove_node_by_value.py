from December.DAY1.Singly_Linked_List import Node
def removeElements(self, head, val):
    dummy = Node()
    dummy.next = head
    prev = dummy
    curr = head

    while curr:
        if curr.val == val:
            prev.next = curr. next
        else:
            prev = curr
        curr =curr.next
    
    return dummy.next