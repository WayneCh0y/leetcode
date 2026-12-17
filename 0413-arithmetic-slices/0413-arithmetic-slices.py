class Solution:
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:
        # n = len(nums)
        # memo = {}

        # def f(i):
        #     if i < 3:
        #         return 0
        #     if i in memo:
        #         return memo[i]
        #     if nums[i-1] - nums[i-2] == nums[i-2] - nums[i-3]:
        #         val = 1 + f(i-1)
        #     else:
        #         val = 0
        #     memo[i] = val
        #     return val
        # res = 0
        # for i in range(3, n+1):
        #     res += f(i)
        # return res

        n = len(nums)
        dp = [0] * n
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                dp[i] = dp[i-1] + 1
        return sum(dp)