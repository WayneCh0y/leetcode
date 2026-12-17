class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        res = 0
        counter = 0
        for num in nums:
            if num == 1:
                counter += 1
                res = max(res, counter)
            else:
                res = max(res, counter)
                counter = 0
        return res