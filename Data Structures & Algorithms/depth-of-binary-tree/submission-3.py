# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # 1. base case --> return 0
        if not root:
            return 0 
        
        # 2. recurse --> left , right
        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        # 3. work --> max(left, right) --> 1 + for root 
        return 1 + max(right, left)

    

# depth = height --> bottom-up 
# recursive dfs

# 1. base case --> return 0
# 2. recurse --> left , right
# 3. work --> max(left, right) --> 1 + for root 

# n / h

