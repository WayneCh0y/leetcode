class Solution:
    def maximumsSplicedArray(self, nums1: list[int], nums2: list[int]) -> int:
        diff1, diff2 = [], []
        n = len(nums1)
        for i in range(n):
            diff1.append(nums1[i] - nums2[i])
            diff2.append(nums2[i] - nums1[i])
        total1, total2 = sum(nums1), sum(nums2)
        def kadane(arr):
            curr = max_so_far = arr[0]
            for a in arr[1:]:
                curr = max(curr+a, a)
                max_so_far = max(curr, max_so_far)
            return max_so_far
        res1 = max(total1, total1 + kadane(diff2))
        res2 = max(total2, total2 + kadane(diff1))
        return max(res1, res2)