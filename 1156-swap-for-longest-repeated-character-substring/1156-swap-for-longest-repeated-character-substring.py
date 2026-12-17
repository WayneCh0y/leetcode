class Solution:
    def maxRepOpt1(self, text: str) -> int:
        n = len(text)
        f = [1] * n
        letter_to_freq = {}
        for char in text:
            if char in letter_to_freq:
                letter_to_freq[char] += 1
            else:
                letter_to_freq[char] = 1
        for i in range(n):
            if i == 0:
                continue
            if text[i] == text[i-1]:
                f[i] = f[i-1] + 1
        g = [1] * n
        for j in range(n-1, -1, -1):
            if j == n-1:
                continue
            if text[j] == text[j+1]:
                g[j] = g[j+1] + 1
        res = 0
        for k in range(n):
            res = max(res, min(f[k] + 1, letter_to_freq[text[k]]))
            if k == 0 or k == n-1:
                continue
            a, b = text[k-1], text[k+1]
            curr = text[k]
            if a == b and a != curr:
                if f[k-1] + g[k+1] < letter_to_freq[a]:
                    res = max(res, f[k-1] + g[k+1] + 1)
                else:
                    res = max(res, f[k-1] + g[k+1])
        return res
