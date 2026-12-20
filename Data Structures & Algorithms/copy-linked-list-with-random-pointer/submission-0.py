"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = Node(0)
        res = dummy
        curr = head
        mapping = {None : None}
        while curr:
            next_ = curr.next
            new = Node(curr.val)
            mapping[curr] = new
            res.next = new
            curr = next_
            res = res.next
        curr = head
        while curr:
            mapping[curr].random = mapping[curr.random]
            curr = curr.next
        return dummy.next