class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        total = 0
        for i in range(n):
            hi = lo = nums[i]
            for j in range(i+1, n):
                hi = max(hi, nums[j])
                lo = min(lo, nums[j])
                total += hi - lo
        return total