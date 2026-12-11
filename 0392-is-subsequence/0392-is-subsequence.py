class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m > n:
            return False
        ptr_1, ptr_2 = 0, 0
        while ptr_1 < m and ptr_2 < n:
            if s[ptr_1] == t[ptr_2]:
                ptr_1, ptr_2 = ptr_1 + 1, ptr_2 + 1
            else:
                ptr_2 += 1
        return ptr_1 == m
    