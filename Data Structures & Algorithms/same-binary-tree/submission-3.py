# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if (not p) and (not q):
            return True
        elif (not p) != (not q) or p.val != q.val:
            return False
        l_subtree = self.isSameTree(p.left, q.left)
        r_subtree = self.isSameTree(p.right, q.right)
        return l_subtree and r_subtree