class Solution:
    def maxEnergyBoost(self, energyDrinkA: List[int], energyDrinkB: List[int]) -> int:
        @cache
        def f(i, d):
            if i <= 0:
                return 0
            if d == 0:
                return energyDrinkA[i-1] + max(f(i-1, 0), f(i-2, 1))
            else:
                return energyDrinkB[i-1] + max(f(i-1, 1), f(i-2, 0))
        
        n = len(energyDrinkA)
        return max(f(n, 0), f(n, 1))