# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        cnt = 0
        def dfs(root, max_val):
            nonlocal cnt
            if not root:
                return
            good = True

            if root.val >= max_val:
                cnt += 1
            max_val = max(max_val, root.val)

            dfs(root.left, max_val)
            dfs(root.right, max_val)
            
        dfs(root, root.val)
        return cnt