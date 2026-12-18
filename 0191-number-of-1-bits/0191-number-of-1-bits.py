class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n > 0:
            if n & 0b01:
                res += 1
            n //= 2
        return res