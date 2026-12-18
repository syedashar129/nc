# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0

        def dfs(node):
            # 1. Base case: empty node has height 0
            if not node:
                return 0

            # 2. Recurse: get heights of left and right subtrees
            left = dfs(node.left)
            right = dfs(node.right)

            # 3. Work: check if the arch through this node is the new best
            self.res = max(self.res, left + right)

            # Return straight-line height upward to parent
            return 1 + max(left, right)

        dfs(root)
        return self.res

# diamter = longest height
# recurisve dfs 
# bottom-up --> dfs fn + (1+) on return

# 1. base case
# 2. recurse --> (left, right)
# 3. work --> left + right? 
