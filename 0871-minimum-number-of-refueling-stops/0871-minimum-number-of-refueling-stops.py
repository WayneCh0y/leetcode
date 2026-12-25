import heapq

class Solution:
    def minRefuelStops(self, target: int, startFuel: int, stations: list[list[int]]) -> int:
        stations.sort(key=lambda x:x[0])
        stations.append([target, 0])
        heap = []
        res = 0
        fuel_left = startFuel

        for p, f in stations:
            while p > fuel_left:
                if not heap:
                    return -1
                largest = -heapq.heappop(heap)
                res += 1
                fuel_left += largest
            heapq.heappush(heap, -f)
        return res