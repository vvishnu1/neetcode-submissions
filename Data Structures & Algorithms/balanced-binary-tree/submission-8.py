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
                left_height, right_height = height[node.left], height[node.right]
                if abs(left_height - right_height) > 1:
                    return False
                else:
                    height[node] = 1 + max(left_height, right_height)
        
        return True
        