class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:
        total = 1
        count = 9
        
        for i in range(1, min(n, 10) + 1):
            if i > 1:
                count *= 11-i
            total += count
        return total