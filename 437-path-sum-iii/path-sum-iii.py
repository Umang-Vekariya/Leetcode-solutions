# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        
        cnt = 0
        def dfs(node, currsum):
            nonlocal targetSum, cnt
            if not node:
                return 0

            currsum += node.val
            if currsum == targetSum:
                cnt = 1
            else:
                cnt  = 0
            cnt += dfs(node.left, currsum)
            cnt += dfs(node.right, currsum)
            return cnt
        if not root:
            return 0
        return dfs(root, 0) + self.pathSum(root.left, targetSum) + self.pathSum(root.right, targetSum)
        