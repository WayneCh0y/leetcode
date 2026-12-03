class Solution:
    def rob(self, nums: list[int]) -> int:
        memo = {}
        n = len(nums)
        def f(i, j):
            if i > j:
                return 0
            if i == j:
                return nums[i-1]
            if (i, j) in memo:
                return memo[(i, j)]
            val = max(nums[j-1] + f(i, j-2), f(i, j-1))
            memo[(i, j)] = val
            return val
        if n == 1:
            return nums[0]
        first = f(1, n-1)
        second = f(2, n)
        return max(first, second)