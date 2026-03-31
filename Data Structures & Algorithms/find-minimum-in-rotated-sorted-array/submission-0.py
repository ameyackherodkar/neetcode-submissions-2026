class Solution:
    def findMin(self, nums: List[int]) -> int:
        '''
        Brute Force : Loop through each element to find the min. element. 
        '''
        min = nums[0]
        for i in range(len(nums)):
            if nums[i] < min:
                min = nums[i]

        return min
        