# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        if not root:
            return []
        level = [root]
        res = []
        while level:
            length = 0
            total = 0
            for item in level:
                if item is not None:
                    total += item.val
                    length += 1
            res.append(total / length)
            new = []
            for item in level:
                if item.left is not None:
                    new.append(item.left)
                if item.right is not None:    
                    new.append(item.right)
            level = new
        return res
                