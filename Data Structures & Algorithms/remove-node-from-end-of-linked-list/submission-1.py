# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # length = 0
        # curr = head
        # while curr:
        #     length += 1
        #     curr = curr.next
        # nth = length-n
        # if nth == 0:
        #     return head.next
        # count = 0 
        # new = head
        # while new:
        #     count += 1
        #     if count == nth:
        #         temp = new.next
        #         new.next = temp.next
        #         break
        #     new = new.next
        # return head
        dummy = ListNode(0, head)
        slow = fast = dummy

        for _ in range(n):
            fast = fast.next

        while fast.next:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next

        return dummy.next

        