class Solution:
    def maxSumAfterPartitioning(self, arr: list[int], k: int) -> int:
        memo = {}
        n = len(arr)

        def f(i):
            if i > n:
                return 0
            if i in memo:
                return memo[i]
            curr = 0
            res = 0
            for j in range(1, k+1):
                if i+j-1 > n:
                    break
                curr = max(curr, arr[i+j-2])
                res = max(res, curr*j + f(i+j))
            memo[i] = res
            return res

        return f(1)