from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq1 = Counter(s)
        if len(freq1) <= k:
            return 0
        freq2 = sorted(freq1.values())
        removed = len(freq1) - k
        return sum(freq2[:removed])
