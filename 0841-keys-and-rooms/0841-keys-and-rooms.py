from collections import deque

class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        n = len(rooms)
        visited = [False] * n
        # We always start at room 0
        visited[0] = True
        queue = deque([0])
        counter = 1

        while queue:
            node = queue.popleft()
            for out in rooms[node]:
                if not visited[out]:
                    visited[out] = True
                    counter += 1
                    queue.append(out)
        return counter == n