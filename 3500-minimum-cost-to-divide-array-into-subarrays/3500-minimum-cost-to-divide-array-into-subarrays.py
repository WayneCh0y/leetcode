class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        prefix_nums = [0, nums[0]]
        for num in nums[1:]:
            prev = prefix_nums[-1]
            prefix_nums.append(prev + num)
        prefix_cost = [0, cost[0]]
        for cost in cost[1:]:
            prev = prefix_cost[-1]
            prefix_cost.append(prev + cost)
        dp = [0] + [inf] * n
        for i in range(n+1):
            if i == 0:
                dp[i] = 0
            else:
                for j in range(i):
                    x = prefix_nums[i]*(prefix_cost[i]-prefix_cost[j]) + k*(prefix_cost[n]-prefix_cost[j])
                    dp[i] = min(dp[i], dp[j] + x)
        return dp[n]