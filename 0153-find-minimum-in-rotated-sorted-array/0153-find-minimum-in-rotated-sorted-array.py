class Solution:
    def findMin(self, nums: list[int]) -> int:
        n = len(nums)
        l, r = 0, n-1
        res = nums[0]
        while l <= r:
            mi = (l + r) // 2
            if nums[mi] > nums[r]:
                l = mi+1
            else:
                res = min(res, nums[mi])
                r = mi-1
        return res