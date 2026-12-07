class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        prefix = [nums[0]]
        n = len(nums)
        for i in range(1, n):
            prev = prefix[-1]
            curr = nums[i]
            prefix.append(prev + curr)
        
        for idx, p in enumerate(prefix):
            left = p - nums[idx]
            right = prefix[-1] - p
            if left == right:
                return idx
        
        return -1