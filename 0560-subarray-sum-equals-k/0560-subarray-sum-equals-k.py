class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = [nums[0]]
        n = len(nums)
        for i in range(1, n):
            prev = prefix[-1]
            curr = nums[i]
            prefix.append(prev + curr)
        
        count = {}
        count[0] = 1
        res = 0

        for j in range(n):
            # I want to find an index m such that prefix[j] - prefix[m] == k
            # Equivalently, this is just prefix[m] == prefix[j] - k
            # This can be a lookup of O(1), if we were to loop to find the prefix, it would take O(n)
            # Resulting in overall O(n^{2}) time.
            if prefix[j] - k in count:
                res += count[prefix[j] - k]
            else:
                res += 0
            if prefix[j] in count:
                count[prefix[j]] += 1
            else:
                count[prefix[j]] = 1
        return res