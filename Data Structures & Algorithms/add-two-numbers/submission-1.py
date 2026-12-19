# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        c1 = l1
        c2 = l2
        curr = dummy
        carry = 0
        while c1 or c2 or carry:
            v1 = c1.val if c1 else 0
            v2 = c2.val if c2 else 0
            temp = v1 + v2 + carry
            node = ListNode(temp%10)
            carry = temp//10
            curr.next = node
            curr = node
            c1 = c1.next if c1 else None
            c2 = c2.next if c2 else None
        return dummy.next
        
        
        # a1 = []
        # b1 = []
        # node = l1
        # while node:
        #     if not node:
        #         return 
        #     a1.append(node.val)
        #     node = node.next
        # node = l2
        # while node:
        #     if not node:
        #         return 
        #     b1.append(node.val)
        #     node = node.next
        # a2 = int("".join(map(str,a1[::-1])))
        # b2 = int("".join(map(str, b1[::-1])))
        # res = a2 + b2
        # temp = [int(ch) for ch in str(res)[::-1]]
        # dummy = ListNode()
        # curr = dummy
        # for i in range(len(temp)):
        #     node = ListNode(temp[i])
        #     curr.next = node
        #     curr = node
        # return dummy.next

