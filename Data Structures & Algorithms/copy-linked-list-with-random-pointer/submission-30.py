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
        record = {}
        record[None] = None
        tmp = head
        while tmp is not None:
            record[tmp] = Node(tmp.val)
            tmp = tmp.next
        
        tmp = head

        while tmp is not None:
            record[tmp].next = record[tmp.next]
            record[tmp].random = record[tmp.random]
            tmp = tmp.next
        
        return record[head]



        
        #record will be a dict of mapping of node value to corresponding node ref