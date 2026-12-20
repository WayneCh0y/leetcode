class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [-1] * (2*n)
        stack = []

        for i in range(2*n):
            x = nums[i % n]
            while stack and x > nums[stack[-1]]:
                j = stack.pop()
                res[j] = x
            stack.append(i % n)
        return res[:n]