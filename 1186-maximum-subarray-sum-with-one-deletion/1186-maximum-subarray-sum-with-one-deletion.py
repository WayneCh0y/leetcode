class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        no_del, one_del, res = arr[0], float('-inf'), arr[0]
        for a in arr[1:]:
            one_del = max(one_del+a, no_del)
            no_del = max(no_del+a, a)
            res = max(one_del, no_del, res)
        return res