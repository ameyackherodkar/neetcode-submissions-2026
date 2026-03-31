class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        Approaches :
        1. Brute Force : sort list to avoid duplicates, Triple loop through all no. and get every possible solution TC:O(N^3) SC:O(1)
        2. Sorting : sorting will help eliminate duplicates. 
        """

        res = set()
        nums.sort()
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                for k in range(j+1,len(nums)):
                    if nums[i] + nums[j] + nums[k] == 0:
                        temp = [nums[i],nums[j],nums[k]]
                        res.add(tuple(temp))
        return [list(i) for i in res]


        