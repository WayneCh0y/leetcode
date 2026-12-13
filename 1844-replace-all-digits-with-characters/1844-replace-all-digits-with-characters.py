class Solution:
    def replaceDigits(self, s: str) -> str:
        j = 0
        n = len(s)
        def shift(c, x):
            return chr(ord(c) + x)
        res = ""
        while j < n:
            if j % 2:
                c = s[j-1]
                x = int(s[j])
                replacement = shift(c, x)
                res += replacement
            else:
                res += s[j]
            j += 1
        return res