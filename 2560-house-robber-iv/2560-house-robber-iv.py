class Solution:
    def minCapability(self, nums: List[int], k: int) -> int:
        def can(mi):
            count = 0
            i = 0

            while i < len(nums):
                if nums[i] <= mi:
                    count += 1
                    if count >= k:
                        return True
                    i += 2
                else:
                    i += 1
            return False

        l, r = min(nums), max(nums)
        res = 0
        while l <= r:
            mi = (l + r) // 2
            if can(mi):
                res = mi
                r = mi-1
            else:
                l = mi+1
        return res