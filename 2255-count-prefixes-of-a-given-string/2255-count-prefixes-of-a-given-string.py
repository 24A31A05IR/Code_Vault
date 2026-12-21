class Solution:
    def countPrefixes(self, words: list[str], s: str) -> int:
        c = 0
        for word in words:
            if s[:len(word)] == word:
                c += 1
        return c        
