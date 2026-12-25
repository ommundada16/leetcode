# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        curr = head
        string = ""

        while curr is not None:
            string += str(curr.val)
            curr = curr.next

        i = 0 
        j = len(string)-1

        while i < j:

            if string[i] != string[j]:
                return False
            i += 1
            j -= 1

        return True
        