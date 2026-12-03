# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        prev = None
        minDiff = float('inf')

        def inorder(node):
            nonlocal prev, minDiff

            if node is None:
                return

            inorder(node.left)
            cur = node.val
            if prev is None:
                prev = cur
            else:
                diff = abs(prev - cur)
                minDiff = min(minDiff,diff)
                prev = cur
            inorder(node.right)

        inorder(root)
        return minDiff

