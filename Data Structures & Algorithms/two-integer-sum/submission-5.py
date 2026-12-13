class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hmap = {}
        for i in range(len(nums)):
            if nums[i] not in hmap:
                hmap[nums[i]] = i
                if target-nums[i] in hmap and hmap[target-nums[i]] != i:
                    return(sorted([hmap[nums[i]], hmap[target-nums[i]]]))
            elif target-nums[i] in hmap and hmap[target-nums[i]] != i:
                return(sorted([hmap[nums[i]], i]))
            
