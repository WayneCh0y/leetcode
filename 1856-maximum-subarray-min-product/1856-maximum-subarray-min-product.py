class Solution:
    def maxSumMinProduct(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = [0, nums[0]]

        for num in nums[1:]:
            prev = prefix[-1]
            prefix.append(num + prev)
        

        stack = []
        l_min, r_min = [-1] * n, [n] * n
        for idx, num in enumerate(nums):
            while stack and nums[stack[-1]] > num:
                j = stack.pop()
                r_min[j] = idx
            stack.append(idx)
        stack = []
        for i in range(n-1, -1, -1):
            while stack and nums[stack[-1]] > nums[i]:
                j = stack.pop()
                l_min[j] = i
            stack.append(i)
        
        res = 0
        for i in range(n):
            start_idx = l_min[i]
            end_idx = r_min[i]
            res = max(res, nums[i] * (prefix[end_idx] - prefix[start_idx + 1]))
        return res % (10**9 + 7)