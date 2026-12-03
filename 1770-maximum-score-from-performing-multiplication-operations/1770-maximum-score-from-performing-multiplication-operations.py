class Solution:
    def maximumScore(self, nums: list[int], multipliers: list[int]) -> int:
        memo = {}
        n, m = len(nums), len(multipliers)

        def f(i, j, k):
            if k > m:
                return 0
            if (i, j, k) in memo:
                return memo[(i, j, k)]
            memo[(i, j, k)] = max(
                nums[i-1]*multipliers[k-1] + f(i+1, j, k+1), 
                nums[j-1]*multipliers[k-1] + f(i, j-1, k+1)
            )
            return memo[(i, j, k)]
        return f(1, n, 1)