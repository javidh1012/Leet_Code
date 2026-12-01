# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        def dfs(node,char):
            if not node:
                return 0
            char+=str(node.val)

            if not node.left and not node.right:
                return int(char)

            return dfs(node.left,char) + dfs(node.right,char)
        return dfs(root,'')

#    \
#    How can you adjust the base case so that missing children contribute zero instead of causing a type error?