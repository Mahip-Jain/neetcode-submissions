class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        out = []
        for s in strs:
            for i in range(len(out)):
                if sorted(s) == sorted(out[i][0]):
                    out[i].append(s)
                    break
            else:
                out.append([s])
        return out
