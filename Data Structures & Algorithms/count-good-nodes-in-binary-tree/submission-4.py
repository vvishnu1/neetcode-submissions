# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(node, max_Val):
            if not node:
                return 0
            
            res = 1 if node.val >= max_Val else 0

            max_Val = max(max_Val, node.val)

            res += dfs(node.left, max_Val)

            res += dfs(node.right, max_Val)

            return res
        
        return dfs(root, root.val)