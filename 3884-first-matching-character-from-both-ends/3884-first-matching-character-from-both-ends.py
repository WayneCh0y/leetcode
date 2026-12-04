class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        l, r = 0, n-1
        while l <= r:
            if s[l] == s[r]:
                return l
            l, r = l+1, r-1
        return -1