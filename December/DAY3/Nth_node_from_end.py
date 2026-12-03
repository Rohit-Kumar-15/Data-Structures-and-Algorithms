def nthNodeFromEnd(self, head, n):
    itr = head
    arr = []

    while itr:
        arr.append(itr.val)
        itr = itr.next

    nfromend = len(arr) - n

    if nfromend < 0:
        return None

    return arr[nfromend]
"""
Time Complexity: O(n)
Space Complexity: O(n)
"""

def nthNodeFromEnd(self, head, n):
    fast = head
    slow = head

    for i in range(n):
        if fast is None:
            return None
        fast = fast.next

    while fast:
        fast = fast.next
        slow = slow.next

    return slow.val

"""
Time Complexity: O(1)
Space Complexity: O(1)
"""