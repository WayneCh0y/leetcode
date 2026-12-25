import heapq

class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        heap = []
        courses.sort(key=lambda x:x[1])
        running_time = 0
        for duration, lastday in courses:
            heapq.heappush(heap, -duration)
            running_time += duration
            if running_time > lastday:
                popped = -heapq.heappop(heap)
                running_time -= popped
        return len(heap) 