import heapq

class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
        projects = sorted(zip(capital, profits), key=lambda x:x[0])
        heap = []
        n = len(projects)
        j = 0

        while k > 0:
            while j < n and projects[j][0] <= w:
                heapq.heappush(heap, -projects[j][1])
                j += 1
            if not heap:
                break
            w += -heapq.heappop(heap)
            k -= 1        
        return w