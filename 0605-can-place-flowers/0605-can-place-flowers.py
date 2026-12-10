class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        i, m = 0, len(flowerbed)
        while i < m and n > 0:
            if flowerbed[i] == 1:
                i += 2
            elif i + 1 == m or flowerbed[i+1] == 0:
                n -= 1
                i += 2
            else:
                i += 3
        return n <= 0