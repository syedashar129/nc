# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.is_balanced = True

        def dfs(node):
            # 1. base case
            if not node:
                return 0
            
            # 2. recurse (left, right)
            left = dfs(node.left)
            right = dfs(node.right)

            # 3. work (check diff by more than 1)
            if abs(left - right) > 1:
                self.is_balanced = False
            return 1 + max(left, right)
        
        dfs(root)
        return self.is_balanced
    

# left and rifht differ by at most 3
# recursive dfs 
# n / h
# bottom-top 

# 1. base case
# 2. recurse (left, right)
# 3. work (check diff by more than 1)

# dfs function 
# 1+ in the end to account for the root