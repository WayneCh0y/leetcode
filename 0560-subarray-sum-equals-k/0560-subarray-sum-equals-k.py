from collections import defaultdict

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        count = defaultdict(int)
        count[0] = 1
        running_prefix = 0

        for num in nums:
            # We want to find a j such that prefix[num] - nums[j] == k
            # Or equivalently, nums[j] == prefix[num] - k
            # Is there a previous prefix with value num - k?
            running_prefix += num
            res += count[running_prefix - k]
            count[running_prefix] += 1
        return res
