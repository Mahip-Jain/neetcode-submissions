class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        hmap = {}


        for i in range(len(s)):
            if s[i] in hmap:
                hmap[s[i]] += 1
                if (hmap[s[i]] == 0):
                    del hmap[s[i]]
            else:
                hmap[s[i]] = 1   
            if t[i] in hmap:
                hmap[t[i]] -= 1
                if (hmap[t[i]] == 0):
                    del hmap[t[i]]
            else:
                hmap[t[i]] = -1
        if (hmap == {}):
            return True
        return False

            