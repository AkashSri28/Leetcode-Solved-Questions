# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        """
        :type root: TreeNode
        :type p: TreeNode
        :type q: TreeNode
        :rtype: TreeNode
        """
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
        