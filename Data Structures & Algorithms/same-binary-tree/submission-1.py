# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # 1. base (both same)
        if not p and not q:
            return True 
        if not p or not q:
            return False
        
        # 2. Working (not the same 2 scenarios)
        if p.val != q.val:
            return False
        
        # 3. Recurse 
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)




# base case
    # if not p and not q --> Return True 
# work 
    # if not p and not q and p.val !+ q.val --> return galse 
# recurse 
    # left and right of both