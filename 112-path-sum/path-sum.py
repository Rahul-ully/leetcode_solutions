# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if root is None:
            return False
        if root.val==targetSum and root.left is None and root.right is None:
            return True
        r=targetSum-root.val
        return self.hasPathSum(root.left,r) or self.hasPathSum(root.right,r)
        
        