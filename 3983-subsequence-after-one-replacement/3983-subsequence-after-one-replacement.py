class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m > n:
            return False
        ptr_no, ptr_rep = 0, 0
        ptr_2 = 0
        while ptr_2 < n and ptr_rep < m:
            curr = t[ptr_2]
            if s[ptr_rep] == curr:
                next_rep = ptr_rep + 1
            else:
                next_rep = ptr_rep
            if ptr_no + 1 > next_rep:
                next_rep = ptr_no + 1
            if s[ptr_no] == curr:
                ptr_no += 1
            ptr_rep = next_rep
            ptr_2 += 1
        return ptr_rep == m