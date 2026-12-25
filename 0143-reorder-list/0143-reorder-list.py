# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head or not head.next:
            return

        temp = head
        c = temp

        slow = head 
        fast = head.next

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        th = slow.next
        slow.next = None
        
        #reversign 2nd half
        prev = None
        th_curr = th

        while th_curr is not None:
            a = th_curr.next
            th_curr.next = prev
            prev = th_curr
            th_curr = a

        th = prev

        while c and th:
            a = c.next
            c.next = th
            c = a
            b = th.next
            th.next = c
            th = b

        # return temp



            
