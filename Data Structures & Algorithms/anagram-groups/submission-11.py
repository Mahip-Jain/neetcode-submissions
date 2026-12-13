class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = {}
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord("a")] += 1
            x = tuple(count)
            if x in hmap:
                hmap[x].append(s)
            else:
                hmap[x] = [s]
        return list(hmap.values())
        # l = []
        # hmap = {}

        # for i in strs:
        #     x = "".join(sorted(i))
        #     if x in hmap:
        #         l[hmap[x]].append(i)
        #     else:
        #         hmap[x] = len(l)
        #         l.append([i])

        # for i in strs:
        #     for j in range(len(l)):
        #         # if sorted(l[j][0]) == sorted(i):
        #         #     l[j].append(i)
        #         #     break

        #         if self.checkAnagram(l[j][0], i):
        #             l[j].append(i)
        #             break

        #         # if Counter(l[j][0]) == Counter(i):
        #         #     l[j].append(i)
        #         #     break
        #     else:
        #         l.append([i])
    #     return l
    # def checkAnagram(self, a, b):
    #     if len(a) != len(b):
    #         return False
    #     mapa = {}
    #     mapb = {}
    #     for i in range(len(a)):
    #         mapa[a[i]] = 1 + mapa.get(a[i], 0)
    #         mapb[b[i]] = 1 + mapb.get(b[i], 0)
    #     if mapa == mapb:
    #         return True
    #     return False
            

            