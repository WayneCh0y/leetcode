class Solution:
    def answerQueries(self, nums: list[int], queries: list[int]) -> list[int]:
        nums.sort()
        prefix = [nums[0]]
        for num in nums[1:]:
            prev = prefix[-1]
            curr = num
            prefix.append(prev + curr)
        n = len(prefix)
        result = []
        for val in queries:
            l, r = 0, n-1
            res = 0
            while l <= r:
                mi = (l + r) // 2
                if prefix[mi] <= val:
                    res = mi + 1
                    l = mi + 1
                else:
                    r = mi - 1
            result.append(res)
        return result