class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = {}
        count = [[] for i in range(len(nums) + 1)]
        for n in nums:
            hmap[n] = 1 + hmap.get(n, 0)
        for key, value in hmap.items():
            count[value].append(key)
        x = 0
        ans = []
        for i in reversed(count):
            if len(ans) == k:
                return ans
            if i != []:
                for j in i:
                    ans.append(j)
            


        