from bisect import bisect_right

class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        n = len(coins)
        coins = sorted(coins, key=lambda x:x[0])

        first = [coin[0] for coin in coins]
        last = [coin[1] for coin in coins]
        prefix = [0] * (n + 1)
        for i, (l, r, c) in enumerate(coins):
            prefix[i+1] = prefix[i] + (r-l+1)*c

        amount = []

        for a, b, _ in coins:
            for start in (a, b-k+1):
                end = start + k - 1
                i = bisect_left(last, start)
                j = bisect_right(first, end)-1
                if i > j:
                    continue
                total = prefix[j+1] - prefix[i]
                total -= max(0, start-coins[i][0]) * coins[i][2]
                total -= max(0, coins[j][1] - end) * coins[j][2]
                amount.append(total)

        def can(mi):
            for a in amount:
                if a >= mi:
                    return True
            return False
        
        l, r = 0, prefix[n]
        res = 0
        while l <= r:
            mi = (l + r) // 2
            if can(mi):
                res = mi
                l = mi + 1
            else:
                r = mi - 1
        return res
        