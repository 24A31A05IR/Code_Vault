class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for x in s:
            if not stack:
                stack.append(x)
            elif ord(stack[-1]) % 26 == (ord(x) + 1) % 26 or ord(stack[-1]) % 26 == (ord(x) - 1) % 26:
                stack.pop()
            else:
                stack.append(x)
        
        return "".join(stack)