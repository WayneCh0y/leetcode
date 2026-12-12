class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        n = len(arr)
        right = arr[n-1]
        arr[n-1] = -1
        for i in range(n-2, -1, -1):
            if arr[i] > right:
                arr[i], right = right, arr[i]
            else:
                arr[i] = right
        return arr