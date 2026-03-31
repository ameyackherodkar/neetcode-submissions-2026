class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        """
        Brute Force Approach : two for loops starting from i and i+1, nums[i]+nums[j] == 7, return output TC:O(n^2) SC:O(1)
        Sorting Approach : create a copy of array and sort it, use two pointer one at 0 and another at len(nums), compare, if sum equals target return, 
                        if sum less than the target move pointer from left else move pointer from right TC:O(nlogn) SC

        Hash Map (Two pass) : 
        """
        

        #Sorting approach
        A = []

        for i,num in enumerate(nums):
            A.append([num,i])

        A.sort()

        i,j=0,len(nums)-1

        while i < j:
            cur = A[i][0] + A[j][0]
            if cur == target:
                return [min(A[i][1],A[j][1]),
                        max(A[i][1],A[j][1])]
            elif cur < target:
                i += 1
            else:
                j -= 1
        
        return []

        

