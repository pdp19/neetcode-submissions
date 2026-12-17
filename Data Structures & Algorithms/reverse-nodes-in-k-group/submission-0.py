# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        n = 0
        curr = head
        while curr:
            n += 1
            curr = curr.next
        dummy = ListNode()
        dummy.next = head
        prev = None
        node = head
        group_prev = dummy
        j = n
        for i in range(0,n,k):
            curr = node
            tail = curr
            if j >= k:
                for l in range(k):
                    temp = curr.next
                    curr.next = prev
                    prev = curr
                    curr = temp
                group_prev.next = prev
                group_prev = tail
                node = curr
                prev = None
                tail.next = curr
            else:
                prev = curr
            j -= k
        return dummy.next

