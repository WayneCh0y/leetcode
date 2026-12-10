class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        num_to_idx = {}
        for idx, num in enumerate(nums):
            if num in num_to_idx:
                num_to_idx[num].append(idx)
            else:
                num_to_idx[num] = [idx]
        for a, b in operations:
            if b not in num_to_idx:
                num_to_idx[b] = []
            for idx in num_to_idx.pop(a):
                nums[idx] = b
                num_to_idx[b].append(idx)
        return nums