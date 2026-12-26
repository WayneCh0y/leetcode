class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        memo = {}
        for bulb in bulbs:
            if bulb in memo:
                memo[bulb] = (memo[bulb] + 1) % 2
            else:
                memo[bulb] = 1
        
        res = []
        for item in memo:
            parity = memo[item]
            if parity:
                res.append(item)
        res.sort()
        return res