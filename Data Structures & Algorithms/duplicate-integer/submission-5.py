class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
         Approach 1 :Need hashmap to store the frequency : 

        """
        # store = {}
        # for num in nums :
        #     if not num in store:
        #         store[num] = 1
        #     else:
        #         return True
        
        # return False

        "Brute Force : use two for loops starting from i and i+1 and compare results until you find duplicate TC :O(n^2) SC: O(1)"
        "Soring : Sort the algo. that should group duplicate values together TC:O(nlogn) SC:O(1)"
        "HashSet: use hashset because it can contains only unique values"

        seen = set()

        for num in nums : 
            if num in seen : 
                return True
            seen.add(num)
            
        return False