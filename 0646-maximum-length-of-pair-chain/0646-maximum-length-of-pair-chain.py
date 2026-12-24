class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        pairs.sort(key=lambda x:x[1])
        last = float('-inf')
        total = 0
        for start, end in pairs:
            if last < start:
                last = end
                total += 1
        return total