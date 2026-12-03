def printReverse(head):
    if head is None:
        return

    printReverse(head.next)
    print(head.val, end=" ")

def printReverse(head):
    stack = []
    itr = head

    while itr:
        stack.append(itr.val)
        itr = itr.next

    while stack:
        print(stack.pop(), end=" ")

"""
Time Complexity: O(n)
Space Complexity: O(n)
"""