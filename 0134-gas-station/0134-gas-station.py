class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        n = len(gas)
        diff = []
        for g, c in zip(gas, cost):
            diff.append(g-c)
        if sum(diff) < 0:
            return -1
        tank, start = 0, 0
        for j in range(n):
            tank += diff[j]
            if tank < 0:
                start = j+1
                tank = 0
        return start