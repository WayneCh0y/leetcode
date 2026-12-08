class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        res = 0
        memo = {0: -1}
        prefix = 0

        for idx, num in enumerate(nums):
            # What I want is there to be an earlier prefix, j, such that prefix[idx]%k == prefix[j]%k.
            # Also need to ensure the length \ge 2
            # In memo, just store the earliest one (since this ensures that the length is greatest)
            prefix += num
            if prefix%k in memo:
                if idx - memo[prefix % k] >= 2:
                    return True
            else:
                memo[(prefix % k)] = idx
        return False