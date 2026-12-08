class Solution:
    def maximumMedianSum(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        left, right = 0, n-1
        res = 0
        while left < right:
            res += nums[right-1]
            left += 1
            right -= 2
        return res