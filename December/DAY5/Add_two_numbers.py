class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        tail = dummy
        sum = 0

        def get_val(l):
            num = 0
            i = 0
            while l:
                num += (l.val) * (10**i)
                i += 1
                l = l.next
            
            return num
        
        sum = get_val(l1) + get_val(l2)

        if sum == 0:
            tail.next = ListNode(0)

        while sum:
            digit = sum%10
            tail.next = ListNode(digit)
            sum = sum//10
            tail = tail.next
        
        return dummy.next


def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    dummy = ListNode()
    res = dummy

    total = carry = 0

    while l1 or l2 or carry:
        total = carry
        if l1:
            total += l1.val
            l1 = l1.next
        if l2:
            total += l2.val
            l2 =l2.next
        
        num = total%10
        carry = total//10
        dummy.next = ListNode(num)
        dummy = dummy.next

    return res.next