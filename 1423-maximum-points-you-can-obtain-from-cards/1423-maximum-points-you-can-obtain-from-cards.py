class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n = len(cardPoints)
        prefix = [0]
        for i in range(n):
            curr = cardPoints[i]
            prev = prefix[-1]
            prefix.append(curr + prev)
        res = 0
        for i in range(k+1):
            pre = prefix[i]
            suf = prefix[n] - prefix[n - k + i]
            res = max(res, pre + suf)
        return res
