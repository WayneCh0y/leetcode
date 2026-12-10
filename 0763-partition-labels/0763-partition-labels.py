class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        last = {}
        for idx, c in enumerate(s):
            last[c] = idx
        
        res = []
        start = 0
        end = 0
        n = len(s)

        for i in range(n):
            end = max(end, last[s[i]])
            if i == end:
                res.append(end-start + 1)
                start = end+1
        return res