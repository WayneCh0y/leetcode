class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        n = len(heights)
        stack = []
        l_min, r_min = [-1]*n, [n]*n
        for i in range(n-1, -1, -1):
            while stack and heights[stack[-1]] > heights[i]:
                j = stack.pop()
                l_min[j] = i
            stack.append(i)
        stack = []
        for i in range(n):
            while stack and heights[stack[-1]] > heights[i]:
                j = stack.pop()
                r_min[j] = i
            stack.append(i)
        res = 0
        for i in range(n):
            left = l_min[i]
            right = r_min[i]-1
            curr = heights[i]
            res = max(res, curr*(right-left))
        return res