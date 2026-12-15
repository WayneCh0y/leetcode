class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        l, r = 0, len(nums)-1
        while l <= r:
            mi = (l+r) // 2
            if nums[mi] == target:
                return mi
            if nums[mi] > target:
                r = mi-1
            else:
                l = mi+1
        return l