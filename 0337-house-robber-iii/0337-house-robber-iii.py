# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: TreeNode | None) -> int:
        memo = {}
        def f(node, cooldown):
            if node is None:
                return 0
            if (node, cooldown) in memo:
                return memo[(node, cooldown)]
            if cooldown:
                val = f(node.left, False) + f(node.right, False)
            else:
                val = max(
                    node.val + f(node.left, True) + f(node.right, True),
                    f(node.left, False) + f(node.right, False)
                )
            memo[(node, cooldown)] = val
            return val
        return f(root, False)
            