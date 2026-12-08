class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:
        total = sum(nums)
        remainder = total % p
        if remainder == 0:
            return 0
        prefix, res = 0, -1
        smallest = len(nums)
        memo = {0 : -1}

        for idx, num in enumerate(nums):
            # What I want is index j such that total - (prefix[i] - prefix[j]) is divisible by p
            # Equivalently, total % p == (prefix[i]-prefix[j]) % p
            # \iff remainder == (prefix[i] - prefix[j]) % p
            prefix += num
            # There are two ways to get to remainder:
            # prefix[i] % p - prefix[j] % p = remainder - p (if the difference is negative)
            # prefix[i] % p - prefix[j] % p = remainder (if the difference is positive)
            modulo = prefix % p
            if modulo-remainder+p in memo:
                if idx - memo[modulo - remainder + p] < smallest:
                    res = idx - memo[modulo - remainder + p]
                    smallest = res
            elif modulo-remainder in memo:
                if idx - memo[modulo-remainder] < smallest:
                    res = idx - memo[modulo-remainder]
                    smallest = res
            memo[modulo] = idx
        
        return res