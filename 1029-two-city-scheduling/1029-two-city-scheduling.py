class Solution:
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:
        diff = []
        idx = 0
        for a, b in costs:
            diff.append((idx, b-a))
            idx += 1
        
        diff.sort(key=lambda x: x[1])
        print(diff)

        n = len(diff)
        left, right = 0, n-1
        res = 0

        while left < right:
            res += costs[diff[left][0]][1] + costs[diff[right][0]][0]
            left += 1
            right -= 1
        return res