# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution: 
    def sameTree(self, root_1, root_2):
        if (not root_2) and (not root_1):
            return True
        elif (not root_1) != (not root_2) or root_1.val != root_2.val:
            return False
        else:
            return self.sameTree(root_1.left, root_2.left) and self.sameTree(root_1.right, root_2.right)
          
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and not subRoot:
            return True
        if not root and subRoot:
            return False
        elif self.sameTree(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)