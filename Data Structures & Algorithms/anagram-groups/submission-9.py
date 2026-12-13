class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        l = []
        hmap = {}

        for i in strs:
            x = "".join(sorted(i))
            if x in hmap:
                l[hmap[x]].append(i)
            else:
                hmap[x] = len(l)
                l.append([i])
        return l
            

            