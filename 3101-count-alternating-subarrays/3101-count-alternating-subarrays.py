class Solution:
    def countAlternatingSubarrays(self, nums: List[int]) -> int:
        n = len(nums)
        f = [1] * n
        res = 1
        for i in range(n):
            if i == 0:
                continue
            if nums[i] != nums[i-1]:
                f[i] = f[i-1] + 1
            res += f[i]
        return res