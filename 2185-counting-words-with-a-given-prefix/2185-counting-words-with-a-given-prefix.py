class Solution:
    def prefixCount(self, words: list[str], pref: str) -> int:
        c = 0
        n = len(pref)
        for val in words:
            if pref == val[:n]:
                c += 1
        return c        
        