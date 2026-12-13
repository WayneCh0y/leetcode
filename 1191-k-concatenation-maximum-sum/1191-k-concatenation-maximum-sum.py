class Solution:
    def kConcatenationMaxSum(self, arr: list[int], k: int) -> int:
        def kadane(nums):
            best = curr = 0
            for num in nums:
                curr = max(num, curr+num)
                best = max(curr, best)
            return best
        if k == 1:
            return kadane(arr) % (10**9 + 7)
        best = kadane(arr + arr)
        total = sum(arr)
        if total > 0:
            best = max(best, best + (k-2)*total)
        return best % (10**9 + 7)
