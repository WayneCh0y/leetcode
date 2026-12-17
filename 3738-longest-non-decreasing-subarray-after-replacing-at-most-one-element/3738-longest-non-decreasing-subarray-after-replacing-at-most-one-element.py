class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        f = [1] * (n + 1)
        for i in range(2, n+1):
            if nums[i-1] >= nums[i-2]:
                f[i] = f[i-1] + 1
        g = [1] * (n + 2)
        for j in range(n-1, 0, -1):
            if nums[j-1] <= nums[j]:
                g[j] = g[j+1] + 1
        
        # Just for sanitization
        del f[0]
        del g[0]
        del g[-1]

        res = 0
        for k in range(n):
            res = max(res, f[k], g[k])
            if k > 0:
                res = max(res, f[k-1] + 1)
            if k < n-1:
                res = max(res, g[k+1] + 1)
            if 0 < k < n-1 and nums[k-1] <= nums[k+1]:
                res = max(res, 1 + f[k-1] + g[k+1])
        return res