class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        
        f = [0] * (n+1)
        for i in range(1, n+1):
            if nums[i-1] == 1:
                f[i] = f[i-1] + 1
        g = [0] * (n+2)
        for j in range(n, 0, -1):
            if nums[j-1] == 1:
                g[j] = g[j+1] + 1
        res = 0
        for k in range(1, n+1):
            res = max(res, f[k-1] + g[k+1])
        return res