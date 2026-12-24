class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        n = len(s)
        i, j = 0, n
        res = []
        for char in s:
            if char == "I":
                res.append(i)
                i += 1
            else:
                res.append(j)
                j-=1
        res.append(i)
        return res