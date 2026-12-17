# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # 1. base case
        if not root:
            return None

        # 2. work 
        root.left, root.right = root.right, root.left

        # 3. Recurse 
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root

        

    
# recurisve dfs (top-down)
# 1. base case
# 2. work
# 3. recurse

# n / h