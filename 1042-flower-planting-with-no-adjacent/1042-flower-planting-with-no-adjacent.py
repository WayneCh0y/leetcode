class Solution:
    def gardenNoAdj(self, n: int, paths: list[list[int]]) -> list[int]:
        M = [[] for _ in range(n+1)]
        for a, b in paths:
            M[a].append(b)
            M[b].append(a)
        colors = [-1] * (n + 1)

        # def pick_color(node):
        #     used = {colors[neighbours] for neighbours in M[node]}
        #     for c in range(1, 5):
        #         if c not in used:
        #             return c
        
        # for start in range(1, n+1):
        #     if colors[start] != -1:
        #         continue
        #     stack = [start]
        #     colors[start] = pick_color(start)
        #     while stack:
        #         curr = stack.pop()
        #         for nb in M[curr]:
        #             if colors[nb] == -1:
        #                 colors[nb] = pick_color(nb)
        #                 stack.append(nb)
        # return colors[1:]

        # Claude's better answer:
        for node in range(1, n+1):
            used = {colors[neighbour] for neighbour in M[node]}
            for c in range(1, 5):
                if c not in used:
                    colors[node] = c
                    break
        return colors[1:n+1]
