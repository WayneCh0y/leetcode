class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        accounted = [False for _ in range(n)]
        stack = []
        res = 0

        for i in range(n):
            if not accounted[i]:
                res += 1
                accounted[i] = True
                stack.append(i)
                while stack:
                    node = stack.pop()
                    accounted[node] = True
                    for idx, out in enumerate(isConnected[node]):
                        if out == 1 and not accounted[idx]:
                            stack.append(idx)
                            accounted[idx] = True
        return res