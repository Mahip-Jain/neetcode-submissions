class Solution:

    def encode(self, strs: List[str]) -> str:
        r = ""
        for i in strs:
            r += str(len(i)) + "#" + i
        return r
    def decode(self, s: str) -> List[str]:
        i = 0
        length = ""
        r = []
        while i < len(s):
            if s[i] == "#":
                r.append(s[i+1:i+int(length)+1])
                i += int(length) + 1
                length = ""
            else:
                length += s[i]
                i+=1
        return r

