# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if head is None:
            return None

        seen = []

        curr = head

        while curr is not None:
            
            if curr in seen:
                return curr
                

            seen.append(curr)
            curr = curr.next

        return None


