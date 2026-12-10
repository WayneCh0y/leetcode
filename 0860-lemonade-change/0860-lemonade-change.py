class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:      
        bill_to_quantity = {
            5:0,
            10:0,
            20:0
        }
        for bill in bills:
            bill_to_quantity[bill] += 1
            if bill == 10:
                if bill_to_quantity[5] == 0:
                    return False
                else:
                    bill_to_quantity[5] -= 1
            if bill == 20:
                if bill_to_quantity[10] >= 1 and bill_to_quantity[5] >= 1:
                    bill_to_quantity[10] -= 1
                    bill_to_quantity[5] -= 1
                elif bill_to_quantity[5] >= 3:
                    bill_to_quantity[5] -= 3
                else:
                    return False
        return True
