class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        n = len(arr)
        visited = [False]*n
        stack = [start]
        while stack:
            idx = stack.pop()
            if arr[idx] == 0:
                return True
            if visited[idx]:
                continue
            visited[idx] = True
            for j in (idx - arr[idx], idx + arr[idx]):
                if 0 <= j < n and not visited[j]:
                    stack.append(j)
        return False