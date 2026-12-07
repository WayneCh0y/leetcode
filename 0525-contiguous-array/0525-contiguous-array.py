class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        first = {0: -1}
        diff = 0
        res = 0

        for idx, num in enumerate(nums):
            if num == 0:
                diff -= 1
            else:
                diff += 1
            # We want a diff (prefix) at the first index, j, such that diff[idx]-diff[j] == 0
            # Equivalently, diff[idx] == diff[j]
            if diff in first:
                res = max(res, idx - first[diff])
            else:
                first[diff] = idx
        return res