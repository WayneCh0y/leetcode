class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        # I want a prefix with an odd sum. In other words, the prefix modulo 2 should be 1 (\neq 0)
        counts = {
            0: 1,
            1: 0
        }
        prefix = 0
        res = 0
        
        for num in arr:
            prefix += num
            if prefix % 2 == 0:
                # I want odd
                res += counts[1]
                counts[0] += 1
            else:
                # I want even
                res += counts[0]
                counts[1] += 1
        return res % (1000000000 + 7)