class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x:x[1], reverse=True)
        res = 0
        j = 0
        n = len(boxTypes)
        while truckSize and j < n:
            numberOfBoxes = boxTypes[j][0]
            unitsPerBox = boxTypes[j][1]
            if numberOfBoxes < truckSize:
                truckSize -= numberOfBoxes
                res += numberOfBoxes * unitsPerBox
                j += 1
            else:
                res += truckSize * unitsPerBox
                return res 
        return res