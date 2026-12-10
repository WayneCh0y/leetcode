from collections import deque

class Solution:
    def jump(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return 0
        adj = [[] for _ in range(n-1)]
        for idx, num in enumerate(nums):
            if idx == n-1:
                break
            last = num + idx
            for i in range(idx+1, last+1):
                adj[idx].append(i)
        dist = [-1] * n
        dist[0] = 0
        queue = deque([0])
        while queue:
            node = queue.popleft()
            for neighbour in adj[node]:
                if dist[neighbour] == -1:
                    dist[neighbour] = 1 + dist[node]
                    if neighbour == n-1:
                        return dist[neighbour]
                    queue.append(neighbour)
        return -1