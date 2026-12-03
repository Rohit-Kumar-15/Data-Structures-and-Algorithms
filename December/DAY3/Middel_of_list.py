def middleOfList(self, head):
    itr = head
    arr = []

    while itr:
        arr.append(itr.val)
        itr = itr.next

    middle = len(arr) // 2

    return arr[middle]


"""
Time Complexity: O(n)
Space Complexity: O(1)
"""