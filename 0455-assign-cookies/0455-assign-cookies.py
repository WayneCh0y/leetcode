import heapq

class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()

        j = 0
        m = len(s)
        res = 0
        for greed in g:
            while j < m and s[j] < greed:
                j += 1
            if j == m:
                return res
            res += 1
            j += 1
        return res
