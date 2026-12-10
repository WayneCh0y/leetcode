class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        deadline = float('-inf')
        res = 0

        for start, end in intervals:
            if start >= deadline:
                deadline = end
            else:
                res += 1
        return res