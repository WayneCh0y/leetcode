class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        # memo = {}

        # def f(i, canReplace):
        #     if i <= 0:
        #         return 0
        #     if i == 1:
        #         return 1
        #     if (i, canReplace) in memo:
        #         return memo[(i, canReplace)]
        #     if canReplace:
        #         val = max(f(i, False), 2)
        #         if nums[i-1] >= nums[i-2]:
        #             val = max(val, 1 + f(i-1, True))
        #         if i >= 3 and nums[i-1] >= nums[i-3]:
        #             val = max(val, 2 + f(i-2, False))
        #     else:
        #         if nums[i-1] >= nums[i-2]:
        #             val = 1 + f(i-1, False)
        #         else:
        #             val = 1
        #     memo[(i, canReplace)] = val
        #     return val
        
        # n = len(nums)
        # res = 0
        # for i in range(1, n+1):
        #     res = max(res, f(i, True))
        #     if i < n:
        #         res = max(res, f(i, False)+1)
        # return res

        n = len(nums)
        L = [1] * n
        R = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                L[i] = L[i-1] + 1
        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                R[i] = R[i+1] + 1

        ans = max(L)
        for i in range(n):
            if i > 0:
                ans = max(ans, L[i-1] + 1)
            if i < n-1:
                ans = max(ans, R[i+1] + 1)
            if 0 < i < n-1 and nums[i-1] <= nums[i+1]:
                ans = max(ans, L[i-1] + 1 + R[i+1])
        return ans