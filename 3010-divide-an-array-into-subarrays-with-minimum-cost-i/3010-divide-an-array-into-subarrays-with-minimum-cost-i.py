class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        a, b = float('inf'), float('inf')
        for num in nums[1:]:
            if num < a:
                b, a = a, num
            elif num < b:
                b = num
        return nums[0] + a + b