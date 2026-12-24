class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x:x[1], reverse=True)
        res = 0
        n = len(boxTypes)
        for numberOfBoxes, unitsPerBox in boxTypes:
            res += min(numberOfBoxes, truckSize) * unitsPerBox
            truckSize -= min(numberOfBoxes, truckSize)
            if truckSize <= 0:
                return res
        return res