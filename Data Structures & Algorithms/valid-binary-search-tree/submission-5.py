# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def valid(self, root, lower, upper):
        if not root:
            return True
        elif not (root.val < upper and root.val > lower):
            return False
        return self.valid(root.left, lower, root.val) and self.valid(root.right, root.val, upper)

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.valid(root, float("-inf"), float("inf"))