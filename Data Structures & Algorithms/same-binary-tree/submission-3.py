# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # 1. base case 
        if not p and not q:
            return True

        # 2. work 
        if not p or not q or p.val != q.val:
            return False

        # 3. recurse 
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)



# recursive dfs 
# top-bottom 
# n / h 

# 1. base case 
# 2. work (if nodes equal)
# 3. recurse (left, right)

# 



