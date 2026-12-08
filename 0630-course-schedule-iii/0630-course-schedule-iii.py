import heapq

class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        courses.sort(key=lambda x:x[1])
        time = 0
        heap = []

        for duration, last in courses:
            heapq.heappush(heap, -duration)
            time += duration
            if time > last:
                remove = -heapq.heappop(heap)
                time -= remove            
        return len(heap)