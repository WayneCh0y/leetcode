class Solution:
    def goodIndices(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        f = [1] * n
        for i in range(n):
            if i == 0:
                continue
            if nums[i] <= nums[i-1]:
                f[i] = f[i-1] + 1
        g = [1] * n
        for j in range(n-1, -1, -1):
            if j == n-1:
                continue
            if nums[j] <= nums[j+1]:
                g[j] = g[j+1] + 1
        start, end = k, n-k
        res = []
        for l in range(start, end):
            if f[l-1] >= k and g[l+1] >= k:
                res.append(l)
        return res