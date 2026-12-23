from collections import deque

class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        visited = {"0000"}
        invalid = {}
        queue = deque([("0000", 0)])
        for d in deadends:
            invalid[d] = True
        
        while queue:
            curr = queue.popleft()
            if curr[0] in invalid:
                continue
            if curr[0] == target:
                return curr[1]
            d = curr[1]
            for i in range(4):
                for dirs in (-1, 1):
                    change = int(curr[0][i]) + dirs
                    if change < 0:
                        change = 9
                    else:
                        change = change % 10
                    new = curr[0][0:i] + str(change) + curr[0][i+1:]
                    if new not in visited:
                        queue.append((new, d+1))
                        visited.add(new)

        return -1