# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # node = root
        # while node:
        #     if node.val > p.val and node.val > q.val:
        #         node = node.left
        #     elif node.val < p.val and node.val < q.val:
        #         node = node.right
        #     else:
        #         return node
        # Slightly fewer attribute lookups, same big-O:
        pv, qv = p.val, q.val
        if pv > qv:
            pv, qv = qv, pv          # now pv <= qv
        node = root
        while node:
            if qv < node.val:
                node = node.left
            elif pv > node.val:
                node = node.right
            else:
                return node

# TC: O(h)
# SC: O(1)
# Approach: for each node we can see that BST has property on values, we can skip nodes where both nodes cant be present. At any point if both nodes are on different sides, will be lowest anscestor.
        
        