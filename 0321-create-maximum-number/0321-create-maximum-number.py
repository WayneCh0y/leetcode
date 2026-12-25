class Solution:
    def maxNumber(self, nums1: list[int], nums2: list[int], k: int) -> list[int]:
        def take(x, flag):
            stack = []
            if flag:
                # take x from nums1
                deletions = len(nums1)-x
                for num in nums1:
                    while stack and deletions > 0 and stack[-1] < num:
                        stack.pop()
                        deletions -= 1
                    stack.append(num)
            else:
                deletions = len(nums2)-x
                for num in nums2:
                    while stack and deletions > 0 and stack[-1] < num:
                        stack.pop()
                        deletions -= 1
                    stack.append(num)
            return stack[:x]
        def merge(a, b):
            res = []
            i, j = 0, 0
            while i < len(a) or j < len(b):
                if a[i:] > b[j:]:
                    res.append(a[i])
                    i += 1
                else:
                    res.append(b[j])
                    j += 1
            return res
        m, n = len(nums1), len(nums2)
        best = []
        for x in range(max(0, k-n), min(k,m) + 1):
            candidate = merge(take(x, True), take(k-x, False))     
            best = max(best, candidate)
        return best          