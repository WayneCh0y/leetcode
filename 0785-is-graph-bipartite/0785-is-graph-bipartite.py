class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        def prime(color):
            if color == 1:
                return 0
            return 1
        
        n = len(graph)
        colors = [-1] * n
        # color = -1 means unassigned, 0 means one color, and 1 means another

        for s in range(n):
            if colors[s] != -1: # This check is for an isolated node. (outer loop actually)
                continue
            colors[s] = 0
            stack = [s]
            while stack:
                node = stack.pop()
                color = colors[node]
                for neighbour in graph[node]:
                    if colors[neighbour] == color:
                        return False
                    if colors[neighbour] == -1:
                        colors[neighbour] = prime(color)
                        stack.append(neighbour)
        return True