class Solution:
    def totalStrength(self, strength: list[int]) -> int:
        prefix = [0]
        for i, curr in enumerate(strength):
            prefix.append(curr + prefix[-1])
        pp = [0]
        for curr in prefix:
            pp.append(curr + pp[-1])
        # print(prefix)
        n = len(strength)
        stack = []
        left, right = [-1]*n, [n]*n
        for i in range(n):
            while stack and strength[stack[-1]] > strength[i]:
                j = stack.pop()
                right[j] = i
            stack.append(i)
        stack = []
        for i in range(n-1, -1, -1):
            while stack and strength[stack[-1]] >= strength[i]:
                j = stack.pop()
                left[j] = i
            stack.append(i)
        res = 0
        for i in range(n):
            l, r = left[i], right[i]
            total = (i-l) * (pp[r+1] - pp[i+1]) - (r-i)*(pp[i+1] - pp[l+1])
            res = res + (strength[i] * (total))
        return res % (10**9 + 7)