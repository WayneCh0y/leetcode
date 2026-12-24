import heapq

class Solution:
    def reorganizeString(self, s: str) -> str:
        heap = []
        freq = {}
        for c in s:
            if c in freq:
                freq[c] += 1
            else:
                freq[c] = 1
        for k, v in freq.items():
            heapq.heappush(heap, (-v, k))
        
        prev_f, prev_c = 0, ""
        res = ""
        while heap:
            f, c = heapq.heappop(heap)
            f = -f
            res += c
            if prev_f > 0:
                heapq.heappush(heap, (-prev_f, prev_c))
            prev_f, prev_c = f-1, c

        return res if len(res) == len(s) else ""