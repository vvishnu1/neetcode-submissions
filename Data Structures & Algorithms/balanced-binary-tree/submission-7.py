# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        height = {None: 0}
        stack = [root] if root else []
        while stack:
            node = stack[-1]

            if node.left and node.left not in height:
                stack.append(node.left)
            
            elif node.right and node.right not in height:
                stack.append(node.right)
            
            else:
                stack.pop()
                lh, rh = height[node.left], height[node.right]
                if abs(rh - lh) > 1:
                    return False
                else:
                    height[node] = 1 + max(rh, lh)
        
        return True
        