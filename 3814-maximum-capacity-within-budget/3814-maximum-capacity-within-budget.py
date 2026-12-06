class Solution:
    def maxCapacity(self, costs: List[int], capacity: List[int], budget: int) -> int:
        n = len(costs)
        machines = sorted(zip(costs, capacity))
        sorted_costs = [cost for cost, cap in machines]

        prefix = [0] * (n+1)
        for i, (cost, cap) in enumerate(machines):
            prefix[i+1] = max(prefix[i], cap)
        partner = [0] * (n+1)
        for i, (cost, cap) in enumerate(machines):
            j = bisect_left(sorted_costs, budget-cost, 0, i)
            partner[i] = prefix[j]

        def can(mi):
            if mi == 0:
                return True
            for i in range(n):
                cost, cap = machines[i]
                if cost < budget and cap + partner[i] >= mi:
                    return True
            return False
            
        l, r = 0, 200000
        res = 0
        while l <= r:
            mi = (l+r)//2
            if can(mi):
                res = mi
                l = mi+1
            else:
                r = mi-1
        return res