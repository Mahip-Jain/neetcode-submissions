class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ''' 
        first thoughts, only way 3 numbers can equal 0 is if:
        1 negative + 2 positive(the sum of these two positive is equal to negative therefore they are both less than negative)
        1 positive + 2 negative(the sum of these two negatives is equal to positive therefore they are both less than positive)
        3 0's


        it is not possible of all 3 are positive, or all 3 are negative.
        
        so what we can do is we can divide the array into negatives = [] and positives = []
        then for each negative, we look for 2sum positives that add up to it, if we find any we add to the output array
        then for each positive, we look for 2sum negatives that add up to it, if we find any we add to the output array
        then we look for 0's, if there are 3 then return 3, but if there are more than 3 eg. 4 then it becomes complicated because there are 2 triplets for 4
        lets have a seperate zeroes = [] and then run 2sum on that with target 0 for every index and we add all indexes to output array
        so we are doing 2sum which is o(n^2), for every n, so o(n^2)


        what if we sort the array? does that change things?
        so then we will have
        [-4,-1,-1,0,1,2]
        i mean we'd surely have to still use 2sum i dont see how we can have 3 pointers...

        lets go ahead with the 2sum approach, because they dont want to use extra space lets sort the arrays since sorting is less than o(n^2) anyways so it wont increase the time complexity, and then we can use pointers instead of using o(n) space with hashmap which would still have same worst case time complexity o(n^2)


        one more thing we have to return the indices, not the numbers, so how do we keep track of indices while sorting and splitting into arrays? we store [i, nums[i]] when splitting the array, and then sort positives and negatives in place using .sort()

        oh i just read the question again, we dont have to return the indices that was a stupid waste of time.
        therefore for 0's, since they dont want duplicate tripplets, we just need need to check if there are greater than or equal to 3 0's then we add [0,0,0] to output
        but i overlooked another posibility: one 0, one positive, and one negative, in this case lets consider 0 to be a part of positives, not a seperate array so then it will be handled on its own

        i found out one more issue with my code, im removing duplicates but for 2 pos 1 neg the 2 pos can be the same... so then how will 2sum work?
        i guess we could remove duplicates for negs during pos 2sum, and remove duplciates for pos during neg 2sum

        found one more issue with logic
        for the same target, we could have multiple 2sums possible, were only checking for the first one


        i think this logic works, but we are still running into duplicates... 
        eg.
        nums=[-2,0,0,2,2]
        pos = [0, 0, 2, 2]
        neg = [2]
        output = [[0,2,-2],[0,2,-2]] -> duplicate

        one way to handle duplicates is to return list(set(output))
        but that only works if the duplicated triplets are always in the same order.

        ok so the issue seems to be that theres 2 0's and 2 2's so pos = [0, 0, 2, 2], and target is 2 from negs = [2], so we have 2 possible pairings, [0, 2], and [0, 2]. however they both are the same so answers = [[0, 2], [0, 2]]. while adding a new answer we could check if its in answers, but i think that would add time complexity, but lets do it for now.
        '''
        negatives = []
        positives = []
        zerocount = 0
        nums.sort()
        for n in nums:
            if n < 0:
                negatives.append(-n)
            else:
                positives.append(n)
                if n == 0:
                    zerocount+=1

        # now we've split the array into negatives, positives
        output = []
        print(positives)
        print(negatives)

        negs = list(set(negatives))
        pos = list(set(positives))
        for target in negs:
            # 2sum with positives
            l = 0
            r = len(positives) - 1
            answers = []
            while l < r:
                sum = positives[l] + positives[r]
                if sum > target:
                    r -= 1
                elif sum < target:
                    l += 1
                else:
                    if [positives[l], positives[r], -target] not in answers:                
                        answers.append([positives[l], positives[r], -target])
                    r -= 1
            if answers != []:
                for answer in answers:
                    output.append(answer)
        
        print("done with finding neg pos pos")
        
        for target in pos:
            # 2sum with negatives
            # remember that negatives is technically sorted in descending order
            # also remember that negatives were made positive, and so when adding to output we need to add minus sign
            l = 0
            r = len(negatives) - 1
            answers = []
            while l < r:
                sum = negatives[l] + negatives[r]
                if sum > target:
                    l += 1
                elif sum < target:
                    r -= 1
                else:
                    if ([-negatives[l], -negatives[r], target] not in answers):
                        answers.append([-negatives[l], -negatives[r], target])
                    r -= 1
            if answers != []:
                for answer in answers:
                    output.append(answer)
        print("done with finding pos neg neg")
        if zerocount >= 3:
            output.append([0,0,0])

        return output
        # 0,1,2
        # 4,1



        