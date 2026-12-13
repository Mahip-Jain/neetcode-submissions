class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        letters_s = dict()
        letters_t = dict()
        for i in s:
            if i not in letters_s:
                letters_s[i] = 1
            else:
                letters_s[i]+=1
        for i in t:
            if i not in letters_t:
                letters_t[i] = 1
            else:
                letters_t[i]+=1

        for key in letters_s:
            if (not key in letters_t) or (letters_t[key] != letters_s[key]):
                return False
        return True
        
