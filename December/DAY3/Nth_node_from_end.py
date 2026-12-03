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