class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:
        res = 0
        curr = 0
        prev = float('-inf')
        for num in nums:
            if prev < num:
                curr += 1
                prev = num
                res = max(res, curr)
            else:
                res = max(res, curr)
                curr = 1
                prev = num
        return res