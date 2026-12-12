class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # for idx, num in enumerate(nums):
        #     nums[idx] = abs(num)
        # replacement_idx = 0
        # for idx, num in enumerate(nums):
        #     if num < nums[replacement_idx]:
        #         replacement_idx = idx
        # nums[replacement_idx] = 100000
        # nums.sort()
        # return nums[-1] * nums[-2] * nums[-3]
        
        # Or Claude's better answer:
        a = sorted(abs(x) for x in nums)
        return 100000 * a[-1] * a[-2]