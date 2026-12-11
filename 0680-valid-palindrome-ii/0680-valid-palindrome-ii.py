class Solution:
    def validPalindrome(self, s: str) -> bool:
        @cache
        def f(l, r, k):
            if l >= r:
                return True
            if s[l-1] == s[r-1]:
                return f(l+1, r-1, k)
            if s[l-1] != s[r-1] and k > 0:
                return f(l+1, r, k-1) or f(l, r-1, k-1)
            else:
                return False
        return f(1, len(s), 1)