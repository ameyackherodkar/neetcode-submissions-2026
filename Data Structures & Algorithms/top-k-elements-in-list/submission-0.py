class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #Input: nums = [1,2,2,3,3,3] k = 2

        """
        TC : O(n) SC : O(n)
        Foreach num in nums: O(n)
            Hashmap : 
            1 : 1
            2 : 2
            3 : 3
            4 : 2

        I need to find top k elements
        list = [(1,1),(2,2),(2,3)]
        list.sort()

        while len(output) < k:
            output.append(list.pop()[1])

        return output
        """

        if len(nums) <= 1:
            return nums
        
        output = []
        dic = {}

        #create dictionary
        for num in nums:
            if not num in dic:
                dic[num] = 1
            else:
                dic[num] += 1
        
        #create list
        arr = []
        for num,cnt in dic.items():
            arr.append([cnt, num])
        arr.sort() #nlogn


        while(len(output) < k):
            output.append(arr.pop()[1])
        
        return output

        


