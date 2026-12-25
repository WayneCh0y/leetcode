import heapq

class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heap = []
        for s in stones:
            heapq.heappush(heap, -s)
        while heap:
            if len(heap) == 1:
                return -heapq.heappop(heap)
            x, y = -heapq.heappop(heap), -heapq.heappop(heap)
            new = x-y
            if new != 0:
                heapq.heappush(heap, -new)
        return 0
            