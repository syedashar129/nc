# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.isGood = True

        def dfs(node):
            # 1. base case
            if not node:
                return 0

            # 2. recurse
            left = dfs(node.left)
            right = dfs(node.right) 

            # 3. work
            if abs(left - right) > 1:
                self.isGood = False
            return 1 + max(left, right)

        dfs(root)
        return self.isGood

        


    
# true if highblaanced 
# height balanced = height between left and right differ by at most 1

# recursive dfs --> n / h
# bottom-up --> 1 + (root) and dfs method inside 

# 1. base case --> if not root: None
# 2. recurse (left, right)
# 3. work (check if height of left or right > 1 --> false)