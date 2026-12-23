class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        parent = [x for x in range(n)]
        m = len(connections)
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            parent[rb] = ra
            return True
        redundant = []
        for a, b in connections:
            ra, rb = find(a), find(b)
            if ra == rb:
                redundant.append([a, b])
            union(a, b)
        memo = {}
        components = 0
        for p in parent:
            rp = find(p)
            if rp not in memo:
                components += 1
                memo[rp] = True
        if components-1 > len(redundant):
            return -1
        return components-1