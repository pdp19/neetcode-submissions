# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head
        root = head
        dummy = ListNode()
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        curr = slow.next 
        slow.next = None
        prev = None
        while curr:
            next_ = curr.next
            curr.next = prev
            prev = curr
            curr = next_
        new = dummy
        while prev:
            next1 = root.next
            next2 = prev.next
            root.next = prev
            prev.next = next1
            prev = next2
            root = next1

        return dummy.next

        