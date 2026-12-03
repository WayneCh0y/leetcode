class Solution:
    def trap(self, height: list[int]) -> int:
        memo_left = {}
        memo_right = {}
        n = len(height)

        def l(i):
            if i <= 0:
                return 0
            if i in memo_left:
                return memo_left[i]
            val = max(height[i-1], l(i-1))
            memo_left[i] = val
            return val
        def r(i):
            if i > n:
                return 0
            if i in memo_right:
                return memo_right[i]
            val = max(height[i-1], r(i+1))
            memo_right[i] = val
            return val
        res = 0
        for i in range(1, n+1):
            res += min(l(i), r(i)) - height[i-1]
        return res