# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root:
            return TreeNode(val)
        
        stack = []
        stack.append(root)
        while stack:
            curr = stack.pop()
            if val > curr.val:
                if curr.right is None:
                    curr.right = TreeNode(val)
                    break
                stack.append(curr.right)
            elif val < curr.val:
                if curr.left is None:
                    curr.left = TreeNode(val)
                    break
                stack.append(curr.left)
        
        return root
        