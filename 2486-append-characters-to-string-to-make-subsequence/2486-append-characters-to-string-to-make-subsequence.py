class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        m, n = len(s), len(t)
        ptr_1, ptr_2 = 0, 0
        while ptr_1 < m and ptr_2 < n:
            if s[ptr_1] == t[ptr_2]:
                ptr_1, ptr_2 = ptr_1+1, ptr_2+1
            else:
                ptr_1 += 1
        return n-ptr_2