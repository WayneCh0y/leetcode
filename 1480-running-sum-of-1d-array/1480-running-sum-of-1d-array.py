class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        prefix = [nums[0]]
        n = len(nums)
        for i in range(1, n):
            prev = prefix[-1]
            new = nums[i]
            prefix.append(prev + new)
        return prefix