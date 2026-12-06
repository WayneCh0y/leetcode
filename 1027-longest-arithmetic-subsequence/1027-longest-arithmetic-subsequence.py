class Solution:
    def longestArithSeqLength(self, nums: list[int]) -> int:
        n = len(nums)
        memo = {}

        previous = [{} for _ in range(n)]

        for i in range(n):
            for j in range(i):
                diff = nums[i] - nums[j]
                previous[i][diff] = j
        
        def f(i, diff):
            if (i, diff) in memo:
                return memo[(i, diff)]
            if diff not in previous[i-1]:
                return 1
            val = 1 + f(previous[i-1][diff] + 1, diff)
            memo[(i, diff)] = val
            return val
        
        res = 1
        for i in range(1, n+1):
            for diff in previous[i-1]:
                res = max(res, f(i, diff))
        return res