class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map = dict()
        for char in s:
            if char not in map:
                map[char] = 0
            map[char] += 1
        for char in t:
            if char not in map:
                return False
            if map[char] == 0:
                return False
            map[char] -= 1
        for key in map:
            if map[key] != 0:
                return False
        return True