import math

class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        def can(mi):
            total = 0
            for num in nums:
                total += math.ceil(num/mi)
            return total <= threshold
        n = len(nums)
        l, r = 1, sum(nums)
        res = 0
        while l <= r:
            mi = (l + r) // 2
            if can(mi):
                res = mi
                r = mi - 1
            else:
                l = mi + 1
        return res