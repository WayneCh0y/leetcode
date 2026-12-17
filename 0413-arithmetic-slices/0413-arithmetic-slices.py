class Solution:
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:
        n = len(nums)
        memo = {}

        def f(i):
            if i < 3:
                return 0
            if i in memo:
                return memo[i]
            if nums[i-1] - nums[i-2] == nums[i-2] - nums[i-3]:
                val = 1 + f(i-1)
            else:
                val = 0
            memo[i] = val
            return val
        res = 0
        for i in range(3, n+1):
            res += f(i)
        return res