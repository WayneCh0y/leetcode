class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        n = len(nums)
        l, r = 0, n-1
        while l <= r:
            mi = (l + r) // 2
            left = nums[mi-1] if mi > 0 else float('-inf')
            right = nums[mi+1] if mi < n-1 else float('-inf')
            if left < nums[mi] > right:
                return mi
            elif right > nums[mi]:
                l = mi+1
            else:
                r = mi-1 
        return -1