class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        memo = {}
        stack = []
        for c in s:
            if c in memo:
                memo[c] += 1
            else:
                memo[c] = 1

        for c in s:
            if c in stack:
                memo[c] -= 1
                continue
            while stack and stack[-1] > c and memo[stack[-1]] > 1:
                memo[stack[-1]] -= 1
                stack.pop()
            stack.append(c)
        res = ""
        for c in stack:
            res += c
        return res