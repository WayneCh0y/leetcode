import math

class Solution:
    def minimumSize(self, nums: list[int], maxOperations: int) -> int:
        def can(mi):
            operations = 0
            for num in nums:
                operations += math.ceil(num / mi) - 1
            return operations <= maxOperations
        l, r = 1, max(nums)
        res = 0
        while l <= r:
            mi = (l + r) // 2
            if can(mi):
                res = mi
                r = mi - 1
            else:
                l = mi + 1
        return res