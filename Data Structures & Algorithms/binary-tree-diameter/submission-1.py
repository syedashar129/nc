# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0 

        def dfs(curr):
            #1. base case
            if not curr:
                return 0 

            # 2. recurse
            left = dfs(curr.right)
            right = dfs(curr.left)

            # 3. work 
            self.res = max(self.res, left+ right)
            return 1 + max(left, right)

        dfs(root)
        return self.res
            


    
# diamater = height of left + right = recurisve dfs (n / h) 

# 1. base case 
    # if not root --> none 
    # 
# 2. recurse
    # left
    # right
# 3. work
    # get max

# return max diameter
