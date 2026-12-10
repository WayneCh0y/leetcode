class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda x:x[1])
        res = 0
        deadline = float('-inf')
        for start, end in points:
            if start > deadline:
                deadline = end
                res += 1
        return res