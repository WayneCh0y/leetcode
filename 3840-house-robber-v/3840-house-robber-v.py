class Solution:
    def rob(self, nums: List[int], colors: List[int]) -> int:
        memo = {}
        n = len(nums)
        def f(i, color):
            if i <= 0:
                return 0
            if (i, color) in memo:
                return memo[(i, color)]
            if colors[i-1] == color:
                val = f(i-1, -1)
            else:
                val = max(nums[i-1] + f(i-1, colors[i-1]), f(i-1, -1))
            memo[(i, color)] = val
            return val
        return f(n, -1)            