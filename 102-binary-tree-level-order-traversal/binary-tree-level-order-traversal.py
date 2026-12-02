# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        q = collections.deque([root])
        res = []
        while q:
            level_val = []
            for i in range(len(q)):
                node = q.popleft()
                if node:
                    level_val.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if level_val:
                res.append(level_val)
        return res
        