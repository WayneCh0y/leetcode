class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        array = [False] * (n+1)
        for num in nums:
            array[num] = True
        for i, a in enumerate(array):
            if not a:
                return i
        