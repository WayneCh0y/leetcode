class Solution:
    def jobScheduling(self, startTime: list[int], endTime: list[int], profit: list[int]) -> int:
        jobs = sorted(zip(startTime, endTime, profit), key=lambda x:x[1])
        memo = {}
        n = len(jobs)

        def f(i):
            if i <= 0:
                return 0
            if i in memo:
                return memo[i]
            skip = f(i-1)

            l, r = 0, i-2
            next_idx = -1
            while l <= r:
                mi = (l + r) // 2
                if jobs[mi][1] > jobs[i-1][0]:
                    r = mi-1
                else:
                    next_idx = mi
                    l = mi+1
            take = jobs[i-1][2] + f(next_idx+1)
            val = max(take, skip)
            memo[i] = val
            return val
        return f(n)