class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = []
        for i in strs:
            found = False
            for x in output:
                for j in x:
                    if sorted(i) == sorted(j):
                        x.append(i)
                        found = True
                        break
                        
                if found:
                    break
            if not found:
                output.append([i])
        return(output)

                
            

