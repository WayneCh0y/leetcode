class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        result = set()
        for num in nums1:
            result.add(num)
        res = []
        for num in nums2:
            if num in result:
                res.append(num)
                result.remove(num)

        return res