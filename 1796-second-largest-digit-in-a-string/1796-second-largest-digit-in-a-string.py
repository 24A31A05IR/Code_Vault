class Solution:
    def secondHighest(self, s: str) -> int:
        result = []
        for val in s:
            if val.isdigit():
                result.append(val)
        result = list(set(result))
        result.sort()
        n = len(result)
        if n >= 2:
            return int(result[n-2])
        return -1    