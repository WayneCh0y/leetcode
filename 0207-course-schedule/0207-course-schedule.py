from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        in_degree = [0] * numCourses
        M = [[] for _ in range(numCourses)]
        for course, need in prerequisites:
            M[need].append(course)
            in_degree[course] += 1
        queue = deque()
        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)
        res = 0
        while queue:
            take = queue.popleft()
            res += 1
            for unlocked in M[take]:
                in_degree[unlocked] -= 1
                if in_degree[unlocked] == 0:
                    queue.append(unlocked)
        return res == numCourses
