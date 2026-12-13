class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        '''
        given an array of integers: numbers
        numbers is sorted in non-decreasing order

        return the indices (1-indexed) of two numbers, [index1, index2], such that they add up
        to a given target number target
        and index1 < index2

        remember 1 indexed means starting from 0 not 1
        
        note that index1 and index2 cannot be equal, therefore you may not use the same elemnt twice
        there will always be exactly one valid solution, not more, not less
        solution must use o(1) additional space


        eg. 
        numbers = [1,2,3,4]
        target = 3
        just from looking at this we can obviously see 1 + 2 = 3
        so return [1, 2] (index 1 and 2, not numbers 1 and 2)


        brute force: 
        go through array and check every other element and see if sum = target -> O(n^2)
        # time limit exceeded with this solution, obviously very suboptimal O(n^2):
        # for i in range(len(numbers)):
        #     for j in range(len(numbers)):
        #         if j == i:
        #             continue
        #         if numbers[i] + numbers[j] == target:
        #             return [min(i + 1, j + 1), max(i + 1, j + 1)]
        how can we take advantage of the array being sorted
        one idea could be to use hashmaps, thats how we solved twosum earlier, but the question says to use O(1) additional space and hashmap takes O(n) space

        this is where pointers will come in

        first thoughts, similar to palindrome, we have a left pointer starting at 0, and a right pointer starting at the last element
        we check if the sum is equal to target, if not then what do we do with the pointers
        if its greater than the target, then right pointer decreases because that will cause target to decrease
        if it is less than the target, then left pointer increases because that will cause target to increase
        that seems like it will work for the basic [1,2,3,4] scenario
        [1,2,3,4] -> l = 0, r = 3, 1+4 > 3, r-=1
        [1,2,3,4] -> l = 0, r = 2, 1+3 > 3, r-= 1
        [1,2,3,4] -> l = 0, r = 1, 1+2 = 3, return [1,2]


        i have a feeling that this wont work for all test cases though

        '''

        l = 0
        r = len(numbers) - 1
        while l < r:
            if numbers[l] + numbers[r] > target:
                r-=1
                continue
            if numbers[l] + numbers[r] < target:
                l+=1
                continue
            if numbers[l] + numbers[r] == target:
                return [l+1, r+1]



