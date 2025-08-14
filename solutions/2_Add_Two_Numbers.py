class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        dummy = current = ListNode(-1)  

        while l1 or l2 or carry:
            val1 = l1.val if l1 is not None else 0
            val2 = l2.val if l2 is not None else 0

            carry, digit = divmod(val1+val2+carry, 10)

            current.next = ListNode(digit)
            current = current.next

            if l1 is not None:
                l1 = l1.next
            if l2 is not None:
                l2 = l2.next

        return dummy.next  