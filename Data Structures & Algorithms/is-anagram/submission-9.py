class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hmap = {}
        for letter in s:
            if letter in hmap:
                hmap[letter] += 1
            else:
                hmap[letter] = 1
        for letter in t:
            if letter not in hmap:
                return False
            hmap[letter] -= 1
        for letter in hmap:
            if hmap[letter] != 0:
                return False
        return True
