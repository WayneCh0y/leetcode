class Solution:
    def maximumCostSubstring(self, s: str, chars: str, vals: list[int]) -> int:
        map_to = {}
        m = len(chars)
        for i in range(m):
            map_to[chars[i]] = vals[i]
        
        x = []
        for char in s:
            if char in map_to:
                x.append(map_to[char])
            else:
                x.append(ord(char) - 96)
        
        # Now that we got the num array, run Kadane's
        res, curr_sum = max(0, x[0]), x[0]
        for y in x[1:]:
            curr_sum = max(curr_sum + y, y)
            res = max(res, curr_sum)
        return res