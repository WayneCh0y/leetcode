class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        def can(mi):
            split = 1
            total = 0
            for num in nums:
                if total + num > mi:
                    split += 1
                    total = num
                else:
                    total += num
            return split <= k

        l, r = max(nums), sum(nums)
        res = 0
        while l <= r:
            mi = (l + r) // 2
            if can(mi):
                res = mi
                r = mi - 1
            else:
                l = mi + 1
        return res