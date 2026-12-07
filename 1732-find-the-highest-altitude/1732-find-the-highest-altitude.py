class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        largest = 0
        curr = 0

        for g in gain:
            curr += g
            if curr > largest:
                largest = curr
        return largest