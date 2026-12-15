class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        def can(mi):
            running_sum = 0
            total = 1
            for w in weights:
                if running_sum + w > mi:
                    running_sum = w
                    total += 1
                else:
                    running_sum += w
            return total <= days
        l, r = max(weights), sum(weights)
        res = 0
        while l <= r:
            mi = (l + r) // 2
            if can(mi):
                res = mi
                r = mi - 1
            else:
                l = mi + 1
        return res