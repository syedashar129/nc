# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # 1. base case 
        if not q and not p:
            return True
        if not q or not p:
            return False

        # 2. work 
        if p.val != q.val:
            return False

        # 3. recurse 
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right) 

    

# true if same else false 
# same = same structure and same values 
# trees can be empty 
# val can be neg 


# recursive dfs --> min(n, m) / h 
# top-bottom

# 1. base case
# 2. work --> (check if same and equal)
# 3. recurse (left, right)