class Solution:
    def isValid(self, s: str) -> bool:
        openStack = []
        for i in range(len(s)):
            if s[i] in ['(', '{', '[']:
                openStack.append(s[i])
                continue
            if openStack and ((s[i] == ')' and openStack[-1] == '(') or (s[i] == '}' and openStack[-1] == '{') or (s[i] == ']' and openStack[-1] == '[')):
                openStack.pop()
                continue
            return False
        return not openStack

            