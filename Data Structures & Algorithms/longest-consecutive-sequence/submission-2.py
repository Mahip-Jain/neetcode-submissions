class Solution:

    def longestConsecutive(self, nums: List[int]) -> int:
        # 2, 20, 4, 10, 3, 5
        # ''' 2 methods, 1 storing a longest_seq variable, another one storing longest_seq in hashmap value for key n : nums" '''
        # {2, 20, 4, 10, 3, 5}
        
        # hmap = 
        # {
        #     2: 1 + hmap[1]
        #     20: 1 + hmap[19]
        #     4: 1 + hmap[3]
        #     10: 1 + hmap[9]
        #     3: 1 + hmap[2]
        #     5: 1 + hmap[4] = 1 + 1 + 1 + 1
        # }

        hmap = {}
        numset = set()

        def fillConsecutive(n):
            nonlocal hmap
            nonlocal numset
            if n in hmap:
                return hmap[n]
            if n not in numset:
                return 0
            hmap[n] = 1 + fillConsecutive(n - 1)
            return hmap[n]

        for n in nums:
            numset.add(n)
        for n in numset:
            hmap[n] = 1 + fillConsecutive(n - 1)
        max = 0
        for key, value in hmap.items():
            if value > max:
                max = value
        return max
            



        


