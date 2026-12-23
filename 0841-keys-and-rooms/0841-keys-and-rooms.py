from collections import deque

class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        n = len(rooms)
        visited = [False] * n
        queue = deque([0])

        while queue:
            curr = queue.popleft()
            visited[curr] = True
            for room in rooms[curr]:
                if not visited[room]:
                    queue.append(room)
        
        for v in visited:
            if not v:
                return False
        return True