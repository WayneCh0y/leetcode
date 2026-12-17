class Solution:
    def longestMountain(self, arr: list[int]) -> int:
        n = len(arr)
        if n < 3:
            return 0
        
        f = [1] * n
        for i in range(1, n):
            if arr[i] > arr[i-1]:
                f[i] = f[i-1] + 1
        
        g = [1] * n
        for j in range(n-2, -1, -1):
            if arr[j+1] < arr[j]:
                g[j] = g[j+1] + 1
        
        res = 0
        for k in range(n):
            if f[k] > 1 and g[k] > 1:
                res = max(res, f[k] + g[k] - 1)
        return res