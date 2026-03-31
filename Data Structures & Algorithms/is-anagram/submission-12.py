class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        """
        Brute Force : if sorted both arrays should be equal, hence , return sorted(s) == sorted(t) 
        TC : O(nlogn) + O(mlogm) SC: O(1)

        Approach 2 : Using Hash maps TC : O(n) SC: O(n)

        Approach 3 : Using char array since it only contains lower case english letters
        """
        # if len(s) != len(t): return False
        # store = {}

        # for charS in s :
        #     if charS in store:
        #         store[charS] += 1
        #     else:
        #         store[charS] = 1

        # for charT in t:
        #     if (charT in store) and store[charT] > 0:
        #         store[charT] -= 1
        #     else:
        #         return False
        
        # return True

        count = [0] * 26

        for char in s : 
            count[ord(char)-ord('a')] += 1

        for char in t : 
            count[ord(char)-ord('a')] -= 1

        for freq in count:
            if freq != 0:
                return False
            
        return True