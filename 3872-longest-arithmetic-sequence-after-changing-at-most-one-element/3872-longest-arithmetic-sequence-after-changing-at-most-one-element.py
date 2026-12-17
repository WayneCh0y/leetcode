class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        d = [0] * n
        for i in range(1, n):
            d[i] = nums[i] - nums[i-1]

        f = [1] + [2] * (n-1)
        for i in range(2, n):
            if d[i] == d[i-1]:
                f[i] = f[i-1] + 1
        g = [2] * (n-1) + [1]
        for i in range(n-3, -1, -1):
            if d[i+1] == d[i+2]:
                g[i] = g[i+1] + 1
        
        ans = max(3, max(f))

        for i in range(n):
            if i > 0:
                ans = max(ans, f[i-1] + 1)
            if i < n-1:
                ans = max(ans, g[i+1] + 1)
            if 0 < i < n-1:
                gap = nums[i+1] - nums[i-1]
                if gap % 2 == 0:
                    h = gap // 2
                    length = 3
                    if i >= 2 and d[i-1] == h:
                        length += f[i-1] - 1
                    if i + 2 < n and d[i+2] == h:
                        length += g[i+1] - 1
                    ans = max(ans, length)
        return ans