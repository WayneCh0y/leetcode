class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        total = sum(nums)
        n = len(nums)
        if total == x:
            return n
        memo = {0:-1}
        p, res = 0, -1
        largest = float('-inf')

        for idx, num in enumerate(nums):
            # I want to find an index, j, such that p-prefix[j] = total-x
            # Equivalently, prefix[j] = p - total + x
            p += num
            if p - total + x in memo:
                if idx - memo[p - total + x] > largest:
                    res = n - idx + memo[p-total+x]
                    largest = idx - memo[p - total + x]
            if p in memo:
                continue
            else:
                memo[p] = idx
        return res