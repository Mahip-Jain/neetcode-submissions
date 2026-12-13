class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        startingnums = []
        for n in numbers:
            if (n-1) not in numbers:
                startingnums.append(n)
        longest = 0
        for n in startingnums:
            l = 1
            x = n
            while (x+1) in numbers:
                l+=1
                x+=1
            longest = max(l, longest)
        return longest
