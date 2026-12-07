class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        count = {0: 1}
        prefix = 0
        res = 0

        for num in nums:
            # What we want is to find a j such that prefix[i] - prefix[j] == goal
            # Equivalently, we want prefix[j] == prefix[i] - goal
            # Or in other words, does there exist already a prefix[i] - goal?
            if num == 1:
                prefix += 1
            
            if prefix - goal in count:
                res += count[prefix-goal]
            
            if prefix in count:
                count[prefix] += 1
            else:
                count[prefix] = 1
        return res