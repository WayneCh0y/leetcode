class Solution:
    def mostCompetitive(self, nums: list[int], k: int) -> list[int]:
        stack = []
        n = len(nums)
        available = n-k

        for num in nums:
            while stack and available > 0 and stack[-1] > num:
                stack.pop()
                available -= 1
            stack.append(num)
        return stack[:k]