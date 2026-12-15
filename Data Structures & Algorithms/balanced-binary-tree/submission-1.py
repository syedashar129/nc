# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.is_balanced = True

        def dfs(curr):
            # 1. base case
            if not curr:
                return 0

            # 2. recurse
            left = dfs(curr.left)
            right = dfs(curr.right)

            # 3. work
            if abs(left - right) > 1:
                self.is_balanced = False
            
            return 1 + max(left, right) # root

        
        dfs(root)
        return self.is_balanced


    

# true or false 
# bottom up --> basecase + rescurse + work