class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = [nums[0]]
        for i in range(1, n):
            prev = prefix[-1]
            curr = nums[i]
            prefix.append(prev + curr)
        res = -1
        min_so_far = float('inf')
        for idx, p in enumerate(prefix):
            start = prefix[idx] // (idx+1)
            end = (prefix[-1] - prefix[idx]) // max(n-idx-1, 1)
            diff = abs(start-end)
            if diff < min_so_far:
                min_so_far = diff
                res = idx
        return res