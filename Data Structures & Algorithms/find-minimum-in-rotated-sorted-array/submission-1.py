class Solution:
    def findMin(self, nums: List[int]) -> int:
        '''
        Brute Force : Loop through each element to find the min. element. 
        TC :O(n) SC:O(1)
        '''
        # min = nums[0]
        # for i in range(len(nums)):
        #     if nums[i] < min:
        #         min = nums[i]

        # return min
        

        res = nums[0]

        l,r = 0, len(nums)-1

        while l<= r:
            if nums[l] < nums[r]:
                res = min(res,nums[l])
                break

            m = (l + r) // 2
            res = min(res,nums[m])
            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m - 1

        return res
