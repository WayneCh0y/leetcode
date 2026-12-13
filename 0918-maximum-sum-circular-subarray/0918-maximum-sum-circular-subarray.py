class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        best_max, best_min, curr_max, curr_min = nums[0], nums[0], nums[0], nums[0]
        total = sum(nums)
        for num in nums[1:]:
            curr_max = max(curr_max + num, num)
            curr_min = min(curr_min + num, num)
            best_max = max(curr_max, best_max)
            best_min = min(curr_min, best_min)
        if best_max < 0:
            return best_max
        return max(best_max, total-best_min)