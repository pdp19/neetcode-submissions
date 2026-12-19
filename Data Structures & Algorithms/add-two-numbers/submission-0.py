# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        a1 = []
        b1 = []
        node = l1
        while node:
            if not node:
                return 
            a1.append(node.val)
            node = node.next
        node = l2
        while node:
            if not node:
                return 
            b1.append(node.val)
            node = node.next
        a2 = int("".join(map(str,a1[::-1])))
        b2 = int("".join(map(str, b1[::-1])))
        res = a2 + b2
        temp = [int(ch) for ch in str(res)[::-1]]
        dummy = ListNode()
        curr = dummy
        for i in range(len(temp)):
            node = ListNode(temp[i])
            curr.next = node
            curr = node
        return dummy.next

