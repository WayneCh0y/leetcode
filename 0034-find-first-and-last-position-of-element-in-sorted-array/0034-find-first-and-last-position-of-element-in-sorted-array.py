class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        res = [-1, -1]
        l, r = 0, len(nums)-1

        while l <= r:
            mi = (l + r) // 2
            if nums[mi] == target:
                res[0] = mi
                r = mi-1
            elif nums[mi] > target:
                r = mi-1
            else:
                l = mi+1
        
        l, r = 0, len(nums)-1

        while l <= r:
            mi = (l+r) // 2
            if nums[mi] == target:
                res[1] = mi
                l = mi+1
            elif nums[mi] > target:
                r = mi-1
            else:
                l = mi+1

        return res