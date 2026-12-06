class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        in_neighbourhood = {}
        out_neighbourhood = {}
        V = set()
        for pair in pairs:
            in_neighbourhood[pair[0]], in_neighbourhood[pair[1]] = 0, 0
            out_neighbourhood[pair[0]], out_neighbourhood[pair[1]] = 0, 0
            V.add(pair[0])
            V.add(pair[1])

        for pair in pairs:
            in_neighbourhood[pair[1]] += 1
            out_neighbourhood[pair[0]] += 1

        starting_node = -1
        for node in V:
            if out_neighbourhood[node] - in_neighbourhood[node] == 1:
                starting_node = node
                break
        if starting_node == -1:
            starting_node = next(iter(V))
        
        adj = {node: [] for node in V}
        for u, v in pairs:
            adj[u].append(v)
        
        stack = [starting_node]
        path = []

        while stack:
            node = stack[-1]

            if adj[node]:
                next_node = adj[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())
        path.reverse()
        n = len(path)
        res = []
        for i in range(n-1):
            res.append([path[i], path[i+1]])
        return res