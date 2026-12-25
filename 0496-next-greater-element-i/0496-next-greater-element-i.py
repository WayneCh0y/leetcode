class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n = len(nums2)
        stack = []
        r_greater = {}

        for num in nums2:
            while stack and num > stack[-1]:
                greater = stack.pop()
                r_greater[greater] = num
            stack.append(num)
        res = []
        for nums in nums1:
            if nums in r_greater:
                res.append(r_greater[nums])
            else:
                res.append(-1)
        return res