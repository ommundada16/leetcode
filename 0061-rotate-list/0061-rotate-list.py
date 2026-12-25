# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:

        if head is None or head.next is None:
            return head
        n = 0
        temp = head
        while temp:
            n +=1 
            temp = temp.next
        k = k % n

        while k>0:

            c = head
            p = None

            while c.next is not None:
                p = c
                c = c.next
            c.next = head
            head = c
            p.next = None

            k -= 1

        return head

        