class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        counts = {0: 1}
        num_odd = 0
        res = 0

        for num in nums:
            if num % 2 != 0:
                num_odd += 1
            if num_odd - k in counts:
                res += counts[num_odd - k]
            if num_odd in counts:
                counts[num_odd] += 1
            else:
                counts[num_odd] = 1
        return res