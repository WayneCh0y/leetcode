class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        # Just do a monotonic stack
        n = len(temperatures)
        stack = []
        res = [0] * n

        for i, x in enumerate(temperatures):
            while stack and x > temperatures[stack[-1]]:
                j = stack.pop()
                res[j] = i-j
            stack.append(i)
        return res