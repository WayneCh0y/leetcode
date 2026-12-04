class Solution:
    def distMoney(self, money: int, children: int) -> int:
        if money < children:
            return -1
        money -= children
        count = min(money // 7, children)
        money -= count*7
        remaining = children - count

        if remaining == 0 and money > 0:
            count -= 1
        elif remaining == 1 and money == 3:
            count -= 1
        return count