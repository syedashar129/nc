# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # base
        if not root: 
            return None

        # core work 
        root.left, root.right = root.right, root.left

        # recursive subtrees
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root


# optimal: recrusive dfs n / h

# 1. base 
    # if not root --> None
# 2. work 
    # root.left = root.right 
    # root.right = root.left
# 3. delegate to subtrees
    # left 
    # right

# return root