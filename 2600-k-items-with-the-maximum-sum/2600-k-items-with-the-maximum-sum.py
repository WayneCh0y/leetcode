class Solution:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int, numNegOnes: int, k: int) -> int:
        if numOnes >= k:
            return k
        k -= numOnes
        res = numOnes
        if numZeros >= k:
            return res
        k -= numZeros
        return res - (k)