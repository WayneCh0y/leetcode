class Solution:
    def validPartition(self, nums: list[int]) -> bool:
        n = len(nums)
        memo = {}

        def f(i):
            if i <= 0:
                return True
            if i in memo:
                return memo[i]
            val = False
            if i - 1 >= 1 and nums[i-1] == nums[i-2]:
                val = val or f(i-2)
            if i - 2 >= 1:
                if nums[i-1] == nums[i-2] == nums[i-3]:
                    val = val or f(i-3)
                elif nums[i-1] - 1 == nums[i-2] and nums[i-2] - 1 == nums[i-3]:
                    val = val or f(i-3)
            memo[i] = val
            return val
        return f(n)
            