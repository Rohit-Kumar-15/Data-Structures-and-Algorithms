from December.DAY1.Singly_Linked_List import Node
def add1toLLno(l1):
    res = l1

    total = 0
    carry = 1

    while l1 and carry:
        total = l1.val + carry

        l1.val = total%10
        carry = l1.val//10

        if l1.next is None and carry:
            l1.next = Node(carry)

        l1 = l1.next

    return res

"""
Time Complexity: O(n)
Space Complexity: O(1)
"""

