class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        memo = {}
        n = len(nums)
        def f(i):
            if i in memo:
                return memo[i]
            val = 1
            for j in range(1, i):
                if nums[j-1] < nums[i-1]:
                    val = max(val, 1 + f(j))
            memo[i] = val
            return val
        res = 0
        for i in range(1, n+1):
            res = max(res, f(i))
        return res