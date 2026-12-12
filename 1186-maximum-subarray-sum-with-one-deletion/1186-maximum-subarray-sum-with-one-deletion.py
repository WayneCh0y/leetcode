class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        no_del, del_one = arr[0], float('-inf')
        res = arr[0]
        for x in arr[1:]:
            del_one = max(x + del_one, no_del)
            no_del = max(x, x + no_del)
            res = max(res, no_del, del_one)
        return res