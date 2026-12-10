class Solution:
    def largestSumAfterKNegations(self, nums: list[int], k: int) -> int:
        nums.sort()
        for i in range(len(nums)):
            if nums[i] >= 0 or k == 0:
                break
            nums[i] = -nums[i]
            k -= 1
        total = sum(nums)
        if k % 2:
            total -= 2*min(nums)
        return total