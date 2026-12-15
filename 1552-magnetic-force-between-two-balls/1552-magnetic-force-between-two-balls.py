class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        position.sort()
        def can(mi):
            total = 1
            prev = 0
            for idx, pos in enumerate(position):
                if abs(pos - position[prev]) >= mi:
                    prev = idx
                    total += 1
            return total >= m
        l, r = 1, max(position)
        res = 0
        while l <= r:
            mi = (l + r) // 2
            if can(mi):
                res = mi
                l = mi + 1
            else:
                r = mi - 1
        return res