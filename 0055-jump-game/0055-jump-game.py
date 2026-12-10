class Solution:
    def canJump(self, nums: list[int]) -> bool:
        max_idx = 0
        n = len(nums)
        for idx, num in enumerate(nums):
            if idx > max_idx:
                return False
            max_idx = max(max_idx, idx + num)
            if max_idx >= n-1:
                return True
        return False