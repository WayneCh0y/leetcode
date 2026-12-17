class Solution:
    def longestAlternating(self, nums: List[int]) -> int:
        n = len(nums)
        f = [2] * n
        for i in range(n):
            if i == 0:
                f[i] = 1
                continue
            if i == 1:
                if nums[i-1] != nums[i]:
                    f[i] = 2
                else:
                    f[i] = 1
                continue
            if (nums[i]>nums[i-1] and nums[i-1]<nums[i-2]) or (nums[i]<nums[i-1] and nums[i-1]>nums[i-2]):
                f[i] = 1 + f[i-1]
            else:
                if nums[i-1] != nums[i]:
                    f[i] = 2
                else:
                    f[i] = 1
        g = [2] * n
        for j in range(n-1, -1, -1):
            if j == n-1:
                g[j] = 1
                continue
            if j == n-2:
                if nums[j] != nums[j+1]:
                    g[j] = 2
                else:
                    g[j] = 1
                continue
            if (nums[j]>nums[j+1] and nums[j+1]<nums[j+2]) or (nums[j]<nums[j+1] and nums[j+1]>nums[j+2]):
                g[j] = g[j+1] + 1
            else:
                if nums[j] != nums[j+1]:
                    g[j] = 2
                else:
                    g[j] = 1
        # print(f)
        # print(g)
        res = 0
        for k in range(n):
            res = max(res, f[k])
            if k == 0 or k == n-1:
                continue
            a, b = nums[k-1], nums[k+1]
            if a == b:
                continue
            left = 1
            if f[k-1] >= 2 and ((nums[k-2] < a and a > b) or (nums[k-2] > a and a < b)):
                left = f[k-1]
            right = 1
            if g[k+1] >= 2 and ((nums[k+2] < b and b > a) or (nums[k+2] > b and b < a)):
                right = g[k+1]
            res = max(res, left + right)
        return res