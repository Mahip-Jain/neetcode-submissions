class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        prod = 1
        for i in nums:
            prod *= i
        for i in range(len(nums)):
            if nums[i] == 0:
                p = 1
                for j in range(len(nums)):
                    if j != i:
                        p *= nums[j]
                output.append(p)
            else:
                output.append(prod // nums[i])
        return output

        # 
            
                