import heapq

class Solution:
    def furthestBuilding(self, heights: list[int], bricks: int, ladders: int) -> int:
        heap = []
        n = len(heights)
        for idx, h in enumerate(heights):
            if idx == n-1:
                return idx
            climb = heights[idx + 1] - h
            if climb <= 0:
                continue
            heapq.heappush(heap, climb)
            m = len(heap)
            if m > ladders:
                smallest = heapq.heappop(heap)
                bricks -= smallest
            if bricks < 0:
                return idx
        return -1