class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        # Sum of all max minus the sum of all min.
        # We can just use a monotonic stack.

        n = len(nums)
        l_min, l_max, r_min, r_max = [-1]*n, [-1]*n, [n]*n, [n]*n

        stack = []
        for i in range(n-1, -1, -1):
            while stack and nums[stack[-1]] > nums[i]:
                j = stack.pop()
                l_min[j] = i
            stack.append(i)
        stack = []
        for i in range(n-1, -1, -1):
            while stack and nums[stack[-1]] < nums[i]:
                j = stack.pop()
                l_max[j] = i
            stack.append(i)
        stack = []
        for i, num in enumerate(nums):
            while stack and nums[stack[-1]] >= num:
                j = stack.pop()
                r_min[j] = i
            stack.append(i)
        stack = []
        for i, num in enumerate(nums):
            while stack and nums[stack[-1]] <= num:
                j = stack.pop()
                r_max[j] = i
            stack.append(i)
        sum_max = 0
        sum_min = 0
        for i in range(n):
            starts_max = i - l_max[i]
            ends_max = r_max[i] - i
            sum_max = sum_max + (nums[i] * (starts_max * ends_max))

            starts_min = i - l_min[i]
            ends_min = r_min[i] - i
            sum_min = sum_min + (nums[i] * (starts_min * ends_min))
        
        return sum_max - sum_min