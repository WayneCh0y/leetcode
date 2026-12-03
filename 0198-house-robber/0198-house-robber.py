class Solution:
    def rob(self, nums: list[int]) -> int:
        memo = {}
        n = len(nums)
        def f(i):
            if i <= 0:
                return 0
            if i in memo:
                return memo[i]
            val = max(nums[i-1] + f(i-2), f(i-1))
            memo[i] = val
            return val
        return f(n)