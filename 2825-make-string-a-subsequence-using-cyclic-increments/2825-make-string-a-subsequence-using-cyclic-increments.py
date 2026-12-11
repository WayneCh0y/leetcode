class Solution:
    def canMakeSubsequence(self, str1: str, str2: str) -> bool:
        m, n = len(str1), len(str2)
        ptr_1, ptr_2 = 0, 0
        while ptr_1 < m and ptr_2 < n:
            if str1[ptr_1] == str2[ptr_2]:
                ptr_1, ptr_2 = ptr_1+1, ptr_2+1
            else:
                if str1[ptr_1] == 'z' and str2[ptr_2] == 'a':
                    ptr_1, ptr_2 = ptr_1+1, ptr_2+1
                elif chr((ord(str1[ptr_1]) + 1)) == str2[ptr_2]:
                    ptr_1, ptr_2 = ptr_1+1, ptr_2+1
                else:
                    ptr_1 += 1
        return ptr_2 == n