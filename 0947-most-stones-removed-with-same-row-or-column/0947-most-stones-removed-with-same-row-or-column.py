class Solution:
    def removeStones(self, stones: list[list[int]]) -> int:
        parent = {}
        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra
        
        row_first = {}
        col_first = {}
        for idx, coord in enumerate(stones):
            x, y = coord[0], coord[1]
            parent[idx] = idx
            if x in row_first:
                union(row_first[x], idx)
            else:
                row_first[x] = idx
            if y in col_first:
                union(col_first[y], idx)
            else:
                col_first[y] = idx
        components = 0
        n = len(stones)
        for i in range(n):
            if find(i) == i:
                components += 1
        return n - (components)