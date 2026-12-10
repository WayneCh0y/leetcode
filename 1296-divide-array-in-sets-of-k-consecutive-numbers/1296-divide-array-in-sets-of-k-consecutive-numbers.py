class Solution:
    def isPossibleDivide(self, nums: list[int], k: int) -> bool:
        nums.sort()
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        for i, (key, value) in enumerate(list(freq.items())):
            if key not in freq:
                continue
            value = freq[key]
            for j in range(key+1, key+k):
                if j not in freq:
                    return False
                if freq[j] < value:
                    return False
                freq[j] -= value
                if freq[j] == 0:
                    del freq[j]
            del freq[key]
        return True
            