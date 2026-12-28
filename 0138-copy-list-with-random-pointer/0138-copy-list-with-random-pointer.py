class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = Node(0)
        tail = dummy
        org = head
        old_to_new = {}

        # Pass 1: build the copied `next` list and record old -> new nodes
        while org:
            nn = Node(org.val)
            tail.next = nn
            old_to_new[org] = nn

            org = org.next
            tail = tail.next

        # Pass 2: wire `random` using the map so every pointer stays in the copy
        org = head
        iterator = dummy.next
        while iterator:
            iterator.random = old_to_new.get(org.random)
            org = org.next
            iterator = iterator.next

        return dummy.next