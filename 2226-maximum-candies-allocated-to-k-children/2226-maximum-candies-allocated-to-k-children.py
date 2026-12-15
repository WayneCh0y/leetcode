class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        def can(mi):
            total = 0
            for pile_size in candies:
                total += pile_size // mi
            return total >= k
        l, r = 1, max(candies)
        res = 0
        while l <= r:
            mi = (l + r) // 2
            if can(mi):
                res = mi
                l = mi + 1
            else:
                r = mi - 1
        return res