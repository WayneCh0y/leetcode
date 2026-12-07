class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        counts = {0: 1}
        prefix = 0
        res = 0

        # I want an index j such that prefix[i] - prefix[j] == kq for some integer q
        # Equivalently, prefix[i] % k == prefix[j] % k (we want to remove the remainder for both)
        for num in nums:
            prefix += num
            if prefix % k in counts:
                res += counts[prefix % k]
                counts[prefix % k] += 1
            else:
                counts[prefix % k] = 1
        return res
