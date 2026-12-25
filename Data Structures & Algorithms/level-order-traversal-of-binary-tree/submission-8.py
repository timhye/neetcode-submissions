# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        if not root:
            return []
        qu = deque([root])
        while len(qu) >= 1:
            cnt = len(qu)
            scratch = []
            for i in range(cnt):
                node = qu.pop()
                if node.left:
                    qu.appendleft(node.left)
                if node.right:
                    qu.appendleft(node.right)

                scratch.append(node.val)
            
            res.append(scratch)
        
        return res
        

                

        

        