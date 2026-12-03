class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        complement = {}
        for i, num in enumerate(nums):
            if num in complement:
                return [i, complement[num]]
            else:
                complement[(target-num)] = i
        

