class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        hmap = {}
        for letter in s:
            hmap[letter] = 1 + hmap.get(letter, 0)
        for letter in t:
            if hmap.get(letter, 0) == 0:
                return False
            hmap[letter] -= 1
        return True

