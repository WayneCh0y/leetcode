class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        next_greater = {}
        for num in nums2:
            while stack and stack[-1] < num:
                next_greater[stack.pop()] = num
            stack.append(num)
        res = []
        for x in nums1:
            if x in next_greater:
                res.append(next_greater[x])
            else:
                res.append(-1)
        return res