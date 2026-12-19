class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        j = 0
        m = len(s)
        for word in words:
            n = len(word)
            start, end = j, j+n
            if end > m:
                return False
            if s[start : end] != word:
                return False
            j += n
            if j == m:
                return True
        return False