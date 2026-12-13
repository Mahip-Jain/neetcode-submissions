class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        '''
        we have an array
        lets sort it
        so we will get
        [-4, -1, -1, 0, 1, 2]
        we iterate through this sorted arr of nums
        for each n in nums we run 2sum with the target as n * -1
        for every target we find we add it to output
        however how do we make sure that we are not adding something thats already in output?
        eg if for -n as the target, what if there are 2 2sums which are the exact same, eg. -2 + 0 + 2 = 2, and there are 2 2's
        one option is to store output as a set of lists
        ok i just checked you cant store a set of lists but can store a set of tuples
        so store output as a set of tuples, and store each tuple in ascending order (this is o(1) since len(tuple) = 3)
        then at the end iterate through output and convert it to list, but we wouldnt be able to do that in place so this is using additional space O(n)
        we need to do this in o(1) additional space (additional to the o(n) of output)
        so then how do we check duplicates.
        one idea is to store the last checked 2sum, eg. if we've already checked [0, 2], and shifting one of the pointers if we are still checking [0, 2], then skip
        i think this would work because our array is sorted so it would ensure that we get a different 2sum pairing.

        also one more thing i noticed for each n we need to run 2sum only starting from the next element, since all 3sums with the previous n's in it have already been considered so we dont need the previous n's in consideration at all.


        on running the code for the first time i noticed it still creates duplicates because if the same number is there twice, then it is running 2sums for the same target again
        i think this can be solved by storing a lasttarget variable and n = lasttarget then skip, that way we check only distinct targets, while still checking non-distinct/repeated pairings in 2sum because we're not removing repeated elements from the sorted array.
        '''

        nums.sort()
        print(nums)
        output = []
        lasttarget = nums[0]
        for n in range(len(nums) - 1):
            target = -nums[n]
            if n > 0 and lasttarget == target:
                continue
            else:
                lasttarget = target
            lastpairing = []
            l = n+1
            r = len(nums) - 1
            while l < r:
                if lastpairing == [nums[l], nums[r]]:
                    r -= 1
                    continue
                sum = nums[l] + nums[r]
                if sum < target:
                    l += 1
                elif sum > target:
                    r -= 1
                else:
                    output.append([nums[n], nums[l], nums[r]])
                    lastpairing = [nums[l], nums[r]]
                    r -= 1
        return output
