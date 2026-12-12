class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # for idx, num in enumerate(nums):
        #     nums[idx] = abs(num)
        # replacement_idx = 0
        # for idx, num in enumerate(nums):
        #     if num < nums[replacement_idx]:
        #         replacement_idx = idx
        # nums[replacement_idx] = 100000
        # nums.sort()
        # return nums[-1] * nums[-2] * nums[-3]
        
        # Or Claude's better answer (Actually still O(nlogn) because of the sorting):
        # a = sorted(abs(x) for x in nums)
        # return 100000 * a[-1] * a[-2]

        # O(n) solution
        m1 = m2 = 0
        for x in nums:
            x = abs(x)
            if x > m1:
                m1, m2 = x, m1
            elif x > m2:
                m2 = x
        return 100000*m1*m2