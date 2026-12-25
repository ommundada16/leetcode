# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:

        if head is None or head.next is None and n==1:
            return None

        leng = 0
        curr = head 

        while curr:
            leng += 1
            curr = curr.next


        if leng==n:
            temp = head
            head = head.next
            temp.next = None
            return head

        n = leng - n + 1

        prev = None

        curr2 = head 
        pos_count = 1

        while curr2 is not None and pos_count != n:

            pos_count +=1
            prev = curr2
            curr2 = curr2.next

        if prev is not None and curr2 is not None:
            prev.next = curr2.next
            curr2.next = None 

        return head


        

        