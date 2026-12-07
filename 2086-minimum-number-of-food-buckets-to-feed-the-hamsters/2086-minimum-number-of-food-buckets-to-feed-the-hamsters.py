class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = ["."] * n
        res = 0
        for idx, h in enumerate(hamsters):
            if h == "H":
                if idx == 0:
                    if idx + 1 < n and hamsters[idx+1] == ".":
                        buckets[idx+1] = "B"
                        res += 1
                    else:
                        return -1
                else:
                    if buckets[idx-1] == "B":
                        continue
                    else:
                        if idx + 1 < n and hamsters[idx+1] == ".":
                            buckets[idx+1] = "B"
                            res += 1
                        elif hamsters[idx-1] == ".":
                            buckets[idx-1] = "B"
                            res += 1
                        else:
                            return -1
        return res         