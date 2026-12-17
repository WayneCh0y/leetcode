class Solution:
    def validMountainArray(self, arr: list[int]) -> bool:
        n = len(arr)
        if n < 3:
            return False
        
        peaked = False
        peaked_idx = 0
        prev = -1

        for idx, x in enumerate(arr):
            if x == prev:
                return False
            if x > prev and peaked:
                return False
            if x < prev:
                if not peaked:
                    peaked_idx = idx-1
                prev = x
                peaked = True
            else:
                prev = x
        if peaked_idx == 0 or peaked_idx == n-1:
            return False
        return True
