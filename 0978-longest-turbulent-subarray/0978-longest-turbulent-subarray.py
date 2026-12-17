class Solution:
    def maxTurbulenceSize(self, arr: list[int]) -> int:
        n = len(arr)
        f = [2] * n
        for i in range(n):
            if i == 0:
                f[i] = 1
                continue
            if i == 1 and arr[i-1] != arr[i]:
                continue
            if arr[i-1] == arr[i]:
                f[i] = 1
            elif (arr[i] > arr[i-1] and arr[i-1] < arr[i-2]) or (arr[i] < arr[i-1] and arr[i-1] > arr[i-2]):
                f[i] = f[i-1] + 1
        # g = [2] * n
        # for j in range(n-1, -1, -1):
        #     if j == n-1:
        #         g[j] = 1
        #         continue
        #     if j == n-2 and arr[j+1] != arr[j]:
        #         g[j] = 2
        #         continue
        #     if arr[j+1] == arr[j]:
        #         g[j] = 1
        #     elif (arr[j] > arr[j+1] and arr[j+1] < arr[j+2]) or (arr[j] < arr[j+1] and arr[j+1] > arr[j+2]):
        #         g[j] = g[j+1] + 1
        # print(f)
        # print(g)
        # res = 0
        # for k in range(n):
        #     if k == 0:
        #         res = max(res, g[k])
        #         continue
        #     if k == n-1:
        #         res = max(res, f[k])
        #         continue

        #     if (arr[k-1] < arr[k] and arr[k] > arr[k+1]) or (arr[k-1] > arr[k] and arr[k] < arr[k+1]):
        #         res = max(res, f[k] + g[k] - 1)
        # return res
        return max(f)