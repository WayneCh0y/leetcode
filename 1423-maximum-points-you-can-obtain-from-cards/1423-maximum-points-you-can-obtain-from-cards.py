class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        # n = len(cardPoints)
        # prefix = [0]
        # for i in range(n):
        #     curr = cardPoints[i]
        #     prev = prefix[-1]
        #     prefix.append(curr + prev)
        # res = 0
        # for i in range(k+1):
        #     pre = prefix[i]
        #     suf = prefix[n] - prefix[n - k + i]
        #     res = max(res, pre + suf)
        # return res

        # Claude's better O(k) algorithm. We can do it in O(k) time, as we just slide a window of size n-k.
        n = len(cardPoints)
        curr = sum(cardPoints[n-k:])
        res = curr
        for i in range(k):
            curr += cardPoints[i] - cardPoints[n-k+i]
            res = max(curr, res)
        return res
