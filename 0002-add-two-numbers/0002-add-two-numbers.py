# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:

        dummy = ListNode()
        tail = dummy
        t1 = l1
        t2 = l2

        num1 = ""
        num2 = ""

        while t1:
            num1 += str(t1.val)
            t1 = t1.next

        while t2:
            num2 += str(t2.val)
            t2 = t2.next

        res = int(num1[::-1]) + int(num2[::-1])

        if res == 0:
            tail.next = ListNode(0)
            
        while res>0:
            curr_digit = res % 10
            tail.next = ListNode(curr_digit)
            tail = tail.next
            res = res//10

        return dummy.next













        