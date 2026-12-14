class Solution:
    def minSizeSubarray(self, nums: List[int], target: int) -> int:
        running_sum = 0
        memo = {0 : -1}
        arr = nums + nums
        total = sum(nums)
        full_cycles = target // total
        target = target % total
        if target == 0:
            return full_cycles * len(nums)
        res = -1
        for idx, num in enumerate(arr):
            running_sum += num
            # I want to find an index that gives target.
            # running_sum[idx] - running_sum[j] = target
            # Equivalently, running_sum[j] = running_sum[idx] - target
            # Is there an index with running_sum[idx]-target as the prefix?
            if running_sum-target in memo:
                if res != -1:
                    res = min(res, idx-memo[running_sum-target])
                else:
                    res = idx-memo[running_sum-target]
            memo[running_sum] = idx        
        if res == -1:
            return -1
        return res + full_cycles*len(nums)