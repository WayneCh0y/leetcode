class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        # Basically burning CD problem
        people.sort()
        n = len(people)
        l, r = 0, n-1
        result = 0
        while l <= r:
            if people[l] + people[r] <= limit:
                result += 1
                l, r = l+1, r-1
            else:
                result += 1
                r -= 1
            
        return result