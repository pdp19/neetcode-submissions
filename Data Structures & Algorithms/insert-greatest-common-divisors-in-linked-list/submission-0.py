# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        curr = head
        while curr.next:
            temp = curr.next
            new = ListNode(math.gcd(curr.next.val, curr.val))
            curr.next = new
            new.next = temp
            curr = temp
        return head
