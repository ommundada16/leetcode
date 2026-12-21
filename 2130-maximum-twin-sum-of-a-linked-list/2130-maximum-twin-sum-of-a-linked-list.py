# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:

    def reverse_ll(self,head):

        prev = None
        ahead = None
        curr = head

        while curr is not None:
            ahead = curr.next
            curr.next = prev
            prev = curr
            curr = ahead

        head = prev
        return head


    def pairSum(self, head: ListNode | None) -> int:
        
        if head is None:
            return -1

        n = 0
        leng = head 

        while leng is not None:
            n +=1
            leng = leng.next

        n = n//2

        prev = head 
        curr = head.next 

        for i in range(n-1):
            prev = prev.next
            curr = curr.next

        prev.next = None

        sec_head = curr

        sec_head = self.reverse_ll(sec_head)

        first_head = head

        res = 0

        while first_head is not None and sec_head is not None:
            addition = first_head.val + sec_head.val

            res = max(res,addition)
            first_head = first_head.next
            sec_head = sec_head.next

        return res



        
