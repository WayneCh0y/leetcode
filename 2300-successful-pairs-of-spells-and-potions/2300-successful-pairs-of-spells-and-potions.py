class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        pairs = []
        potions.sort(reverse=True)
        m = len(potions)

        for spell in spells:
            l, r = 0, m-1
            res = 0
            while l <= r:
                mi = (l + r) // 2
                if potions[mi]*spell < success:
                    r = mi - 1
                else:
                    res = mi+1
                    l = mi + 1
            pairs.append(res)    
        return pairs