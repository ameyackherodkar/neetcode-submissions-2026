class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        Approaches :
        1. Brute Force : sort list to avoid duplicates, Triple loop through all no. and get every possible solution TC:O(N^3) SC:O(1)
        2. Sorting : sorting will help eliminate duplicates. 
        """

        # res = set()
        # nums.sort()
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         for k in range(j+1,len(nums)):
        #             if nums[i] + nums[j] + nums[k] == 0:
        #                 temp = [nums[i],nums[j],nums[k]]
        #                 res.add(tuple(temp))
        # return [list(i) for i in res]

        res = set()
        nums.sort()
        for i,a in enumerate(nums):
            #handles the duplicates, where if we have same no. in the sequence as previous just continue.
            if i > 0 and a == nums[i-1]:
                continue

            l, r = i+1, len(nums)-1
            while l < r:
                targetSum = a + nums[l]+ nums[r]
                if targetSum > 0:
                    r -= 1
                elif targetSum < 0:
                    l += 1
                else:
                    res.add((a,nums[l],nums[r]))
                    l += 1
                    r -= 1
                    # while nums[l] == nums[l-1] and l < r:
                    #     l += 1
        return [list(i) for i in res]





        