# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:

        if head is None or head.next is None:
            return head

        prev = None
        curr = head 
        ahead = None

        while curr is not None:
            ahead = curr.next
            curr.next = prev
            prev = curr
            curr = ahead 

        head = prev

        return head
            

        