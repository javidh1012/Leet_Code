# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        q = collections.deque([root])
        res = []
        while q:
            qLen = len(q)
            sum_level = 0
            for i in range(qLen):
                node = q.popleft()
                if node:
                    sum_level += node.val
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(sum_level/qLen)
        return res
            
        