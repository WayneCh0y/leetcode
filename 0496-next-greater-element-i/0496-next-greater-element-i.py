class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        m, n = len(nums1), len(nums2)
        memo = {}
        for i in range(n):
            curr = nums2[i]
            memo[curr] = -1
            for j in range(i+1, n):
                x = nums2[j]
                if x > curr:
                    memo[curr] = x
                    break
        res = []
        for num in nums1:
            res.append(memo[num])
        return res
