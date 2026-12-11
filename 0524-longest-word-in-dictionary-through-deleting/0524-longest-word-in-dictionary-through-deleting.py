class Solution:
    def findLongestWord(self, s: str, dictionary: list[str]) -> str:
        dictionary.sort()
        m = len(s)
        n = len(dictionary)
        idx_to_len = [0] * n
        for idx, string in enumerate(dictionary):
            need = len(string)
            ptr_1, ptr_2 = 0, 0
            while ptr_1 < m and ptr_2 < need:
                if s[ptr_1] == string[ptr_2]:
                    ptr_1, ptr_2 = ptr_1+1, ptr_2+1
                else:
                    ptr_1 += 1 
            if ptr_2 == need:
                idx_to_len[idx] = need
        max_so_far = 0
        res = -1
        for idx, length in enumerate(idx_to_len):
            if length > max_so_far:
                res = idx
                max_so_far = length
        return dictionary[res] if res >= 0 else ""