class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        Need hashmap to store the frequency : 

        """
        store = {}
        for num in nums :
            if not num in store:
                store[num] = 1
            else:
                return True
        
        return False