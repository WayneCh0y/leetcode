class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l, r = 0, len(nums)-1
        while l <= r:
            mi = (l + r) // 2
            if nums[mi] == target:
                return mi
            
            if target > nums[mi]:
                l = mi + 1
            else:
                r = mi - 1
        return -1
            