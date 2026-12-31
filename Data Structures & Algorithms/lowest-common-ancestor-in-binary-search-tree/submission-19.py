# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        node = root
        while node is not None:
            if p.val == node.val:
                return p
            elif q.val == node.val:
                return q
            elif (q.val > node.val and p.val < node.val) or (q.val < node.val and p.val > node.val):
                return node
            
            else:
                if p.val < node.val:
                    node = node.left
                else:
                    node = node.right
         

    