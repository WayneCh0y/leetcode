class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        char_to_freq = {}
        for c in s:
            if c in char_to_freq:
                char_to_freq[c] += 1
            else:
                char_to_freq[c] = 1
        total = 0
        distinct = len(char_to_freq)
        required = k - distinct
        