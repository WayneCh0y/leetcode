class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        to = {}
        for mapping in mappings:
            if mapping[0] in to:
                to[mapping[0]].add(mapping[1])
            else:
                to[mapping[0]] = {mapping[1]}
        window = len(sub)
        n = len(s)
        for i in range(n-window+1):
            l, r = i, i+window
            need = ""
            for j in range(l, r):
                need += s[j]
            ok = True
            for idx, c in enumerate(need):
                if c != sub[idx] and c not in to.get(sub[idx], set()):
                    ok = False
                    break
            if ok:
                return True
        return False