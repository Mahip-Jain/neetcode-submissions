class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1 for _ in nums]
        #prefix
        fix  = 1
        for i in range(len(nums) - 1):
            fix *= nums[i]
            output[i+1] = fix
        fix = 1
        for i in reversed(range(1, len(nums))):
            fix *= nums[i]
            output[i-1] *= fix
        return output
            
                