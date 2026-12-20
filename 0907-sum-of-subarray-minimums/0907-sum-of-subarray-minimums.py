class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        n = len(arr)
        l = [-1] * n
        r = [n] * n

        stack = []
        for i, x in enumerate(arr):
            while stack and arr[stack[-1]] >= x:
                stack.pop()
            if stack:
                l[i] = stack[-1]
            stack.append(i)
        
        stack = []
        for i, x in enumerate(arr):
            while stack and arr[stack[-1]] >= x:
                j = stack.pop()
                r[j] = i
            stack.append(i)
        
        res = 0
        for i in range(n):
            starts = i - l[i]
            ends = r[i] - i
            res = (res + (arr[i] * starts * ends)) % (10**9 + 7)
        return res