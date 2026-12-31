class Solution:
    def isValid(self, s: str) -> bool:
        openStack = []
        closeToOpen = {')':'(', '}':'{', ']':'['}
        for i in range(len(s)):
            if s[i] in ['(', '{', '[']:
                openStack.append(s[i])
                continue
            if openStack and (closeToOpen[s[i]] == openStack[-1]):
                openStack.pop()
                continue
            return False
        return not openStack

            