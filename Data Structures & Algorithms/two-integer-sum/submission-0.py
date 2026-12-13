class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # o(n^2)
        # brute force
        # take all possible pairs

        # o(n)
        # single pass
        # hashmap - value : index
        hashmap = {}
        for i in range(len(nums)):
            if target-nums[i] in hashmap:
                return sorted([hashmap[target-nums[i]], i])
            hashmap[nums[i]] = i

