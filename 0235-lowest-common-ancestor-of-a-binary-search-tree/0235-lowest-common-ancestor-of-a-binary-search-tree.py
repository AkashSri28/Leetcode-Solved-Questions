# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def dfs(self, node: 'TreeNode', p: 'TreeNode', q: 'TreeNode'):
        if node:
            if node == p or node == q:
                return node
            else:
                left = self.dfs(node.left, p, q)
                right = self.dfs(node.right, p, q)
                if left and right:
                    return node
                elif left or right:
                    return left or right
                else:
                    return None
        return None

    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        return self.dfs(root, p, q)

        
        