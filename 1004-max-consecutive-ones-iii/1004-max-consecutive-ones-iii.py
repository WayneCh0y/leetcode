class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        n = len(nums)
        prefix = [0] * (n + 1)

        for i in range(n):
            prefix[i+1] = prefix[i] + nums[i]

        def can(mi):
            for l in range(n-mi+1):
                ones = prefix[l+mi] - prefix[l]
                zeros = mi - ones
                if zeros <= k:
                    return True
            return False
        left, right = k, n
        res = 0
        while left <= right:
            mi = (left + right) // 2
            if can(mi):
                res = mi
                left = mi + 1
            else:
                right = mi - 1
        return res