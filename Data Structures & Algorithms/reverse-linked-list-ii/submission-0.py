# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        
        k = 0
        curr = head
        prev = None
        reverse = False
        while curr:
            k += 1
            if k == left:
                first = prev
                prev = None
                new_curr = curr
                j = 0
                while j <= right-left:
                    j += 1
                    new = new_curr.next
                    new_curr.next = prev
                    prev = new_curr
                    new_curr = new
                reverse = True
                curr.next = new_curr
                if first:
                    first.next = prev
                else:
                    head = prev
            if reverse:
                break
            prev = curr
            curr = curr.next
        return head