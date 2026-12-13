class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #hashmap/dict
        if len(s) != len(t):
            return False
        smap = {}
        tmap = {}
        for i in range(len(s)):
            smap[s[i]] = smap.get(s[i], 0) + 1
            tmap[t[i]] = tmap.get(t[i], 0) + 1
        for letter in smap:
            if tmap.get(letter) != smap.get(letter):
                return False
        return True

        #sort
        if sorted(s) == sorted(t):
            return True
        return False
