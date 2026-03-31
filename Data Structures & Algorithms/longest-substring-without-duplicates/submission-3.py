class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        '''
        Brute Force Approach : TC O(n) SC O(1)
        '''
        res = 0
        temp_count = 0
        
        for i in range(0,len(s)):
            seen = set()
            for j in range(i,len(s)):
                if s[j] in seen : 
                    break
                seen.add(s[j])
            res = max(res,len(seen))

        return res

        '''
        Hash Set Approach: 
        '''

        



