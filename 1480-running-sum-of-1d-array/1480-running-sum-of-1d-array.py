class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        running_sum = []
        prev = 0
        for num in nums:
            running_sum.append(num + prev)
            prev = num + prev
        return running_sum