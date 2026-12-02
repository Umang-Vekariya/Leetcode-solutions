# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        def collect_leaf_values(root, leaf_values):
            if not root:
                return
            if not root.right and not root.left:
                leaf_values.append(root.val)
            
            collect_leaf_values(root.left, leaf_values)
            collect_leaf_values(root.right, leaf_values)

        leaf_vals1 = []
        leaf_vals2 = []

        collect_leaf_values(root1, leaf_vals1)
        collect_leaf_values(root2, leaf_vals2)

        return leaf_vals1 == leaf_vals2