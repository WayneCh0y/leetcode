class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        l, r = 0, n-1
        while l <= r:
            mi = (l+r)//2
            if nums[mi] == target:
                return mi
            if nums[l] <= nums[mi]:
                if nums[l] <= target < nums[mi]:
                    r = mi - 1
                else:
                    l = mi + 1
            else:
                if nums[mi] < target <= nums[r]:
                    l = mi + 1
                else:
                    r = mi-1
        return -1