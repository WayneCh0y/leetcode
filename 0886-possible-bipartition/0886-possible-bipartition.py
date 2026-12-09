class Solution:
    def possibleBipartition(self, n: int, dislikes: list[list[int]]) -> bool:
        def complement(color):
            if color == 1:
                return 0
            return 1
        
        M = [[] for _ in range(n+1)]
        for a, b in dislikes:
            M[a].append(b)
            M[b].append(a)
        color = [-1] * (n + 1)

        for node in range(1, n+1):
            if color[node] != -1:
                continue

            color[node] = 1
            stack = [node]
            while stack:
                x = stack.pop()
                for other in M[x]:
                    if color[other] == color[x]:
                        return False
                    if color[other] == -1:
                        stack.append(other)
                        color[other] = complement(color[x])
        return True