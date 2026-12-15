class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        def can(mi):
            total = 0
            for t in time:
                total += mi // t
            return total >= totalTrips
        l, r = 1, min(time)*totalTrips
        res = 0
        while l <= r:
            mi = (l + r) // 2
            if can(mi):
                res = mi
                r = mi - 1
            else:
                l = mi + 1
        return res