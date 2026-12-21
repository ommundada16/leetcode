# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


# solution i wrote - (very complicated and didnt pass all the testcases)
# class Solution:
#     def oddEvenList(self, head: ListNode | None) -> ListNode | None:

#         last = head
        

#         if head is None or head.next is None or head.next.next is None:
#             return head

#         n=0
#         while last.next is not None:
#             n += 1
#             last = last.next

#         global_last = last 

#         i = 2

#         prev = head
#         curr = head.next

#         while curr is not global_last:

#             if i%2 == 0 or (i%2==0 and curr is global_last):
#                 prev.next = curr.next
#                 curr.next = None 
#                 last.next = curr
#                 last = last.next
#                 curr = prev.next
#                 # i += 1


#             if curr is not global_last and i<n:
#                 prev = prev.next
#                 curr = curr.next
#                 i += 2
#             # elif curr is global_last and n%2==0:

                

#         return head



class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:

        if head is None or head.next is None:
            return head 

        odd = head 
        even = head.next 
        even_head = even 

        while even is not None and even.next is not None:

            odd.next = even.next
            odd = odd.next 

            even.next = odd.next
            even = even.next

        odd.next = even_head

        return head 
        