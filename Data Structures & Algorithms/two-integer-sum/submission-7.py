class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        """
        Brute Force Approach : two for loops starting from i and i+1, nums[i]+nums[j] == 7, return output TC:O(n^2) SC:O(1)
        Sorting Approach : create a copy of array and sort it, use two pointer one at 0 and another at len(nums), compare, if sum equals target return, 
                        if sum less than the target move pointer from left else move pointer from right TC:O(nlogn) SC:O(n)

        Hash Map (Two pass) : Create value and compliment pair and at the same time look for target, if you get return it
        """
        

        #Sorting approach
        # A = []

        # for i,num in enumerate(nums):
        #     A.append([num,i])

        # A.sort()

        # i,j=0,len(nums)-1

        # while i < j:
        #     cur = A[i][0] + A[j][0]
        #     if cur == target:
        #         return [min(A[i][1],A[j][1]),
        #                 max(A[i][1],A[j][1])]
        #     elif cur < target:
        #         i += 1
        #     else:
        #         j -= 1
        
        # return []

        #HashMap Approach : 2 pass

        # store = {}

        # for i,num in enumerate(nums):
        #     store[num] = i
        
        # for i,num in enumerate(nums):
        #     diff = target - num
        #     if diff in store and store[diff] != i:
        #         return [i,store[diff]]      
        # return []

        #hashmap : 1 pass
        store = {}

        for i,n in enumerate(nums):
            diff = target - n
            if diff in store:
                return [store[diff],i]
            store[n] = i


        

