from itertools import product

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        relevant_bulbs = min(n, 6)
        distinct_states = set()

        for press_all, press_even, press_odd, press_3k1 in product([0, 1], repeat=4):
            leftover = presses - (press_all + press_even + press_odd + press_3k1)
            if leftover < 0 or leftover % 2 != 0:
                continue
            state = []
            for bulb in range(1, relevant_bulbs + 1):
                toggles = press_all
                if bulb % 2 == 0:
                    toggles += press_even
                else:
                    toggles += press_odd
                if bulb % 3 == 1:
                    toggles += press_3k1
                state.append(toggles % 2)
            distinct_states.add(tuple(state))
        return len(distinct_states)