def hasCycle(self, head) -> bool:
    fast = head
    slow = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if fast == slow:
            return True
    return False

"""
Time Complexity: O(n)
Space Complexity: O(1)

We use two pointer approach slow and fast the fast pointer iterates twice as fast as the slow pointer if they eventually meet
then they are in a cycle if the loop ends before that it isnt in a cycle
"""