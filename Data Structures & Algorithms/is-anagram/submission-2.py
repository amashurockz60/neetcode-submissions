class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map = {}
        for char in s:
            map[char] = map.get(char, 0) + 1
        for char in t:
            if map.get(char, 0) == 0:
                return False
            map[char] -= 1
        for key in map:
            if map[key] != 0:
                return False
        return True