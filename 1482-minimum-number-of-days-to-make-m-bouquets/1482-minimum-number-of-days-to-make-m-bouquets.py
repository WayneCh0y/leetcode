class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        n = len(bloomDay)
        def can(mi):
            bouquets = 0
            bloomed = [False] * n
            for idx, _ in enumerate(bloomed):
                if bloomDay[idx] <= mi:
                    bloomed[idx] = True
            adj = 0
            for j, b in enumerate(bloomed):
                if bloomed[j]:
                    adj += 1
                else:
                    adj = 0
                if adj >= k:
                    bouquets += 1
                    adj = 0
            return bouquets >= m
        l, r = 1, max(bloomDay)
        res = -1
        while l <= r:
            mi = (l + r) // 2
            if can(mi):
                res = mi
                r = mi - 1
            else:
                l = mi + 1
        return res