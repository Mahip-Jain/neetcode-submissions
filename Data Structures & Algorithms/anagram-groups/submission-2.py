class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = {}
        output = []
        count = 0
        for i in strs:
            s = "".join(sorted(i))
            if s not in hmap:
                output.append([i])
                hmap[s] = count
                count+=1
            else:
                output[hmap[s]].append(i)
        return output

        

                
            

