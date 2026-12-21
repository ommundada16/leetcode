# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:

        curr = head

        if head is None or head.next is None:
            head = None 
            return head


        n = 0

        while curr is not None:
            n += 1
            curr = curr.next

        n = n//2

        curr = head.next
        prev = head 
        idx = 1

        while idx < n and curr.next is not None:
            prev = prev.next
            curr = curr.next
            idx += 1

        prev.next = curr.next
        curr.next = None

        return head



        
            
        