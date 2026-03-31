class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        '''
        Brute Force Approach : TC O(n*m) SC O(m)
        '''
        # res = 0
        # temp_count = 0
        
        # for i in range(0,len(s)):
        #     seen = set()
        #     for j in range(i,len(s)):
        #         if s[j] in seen : 
        #             break
        #         seen.add(s[j])
        #     res = max(res,len(seen))

        # return res

        '''
        Sliding Window Approach : TC :O(n) SC:O(m)
        expand the window by moving the right pointer.
        If we ever see a repeated character, we shrink the window from the left until the duplicate is removed.
        Hence, window always represents a valid substring, and we track its maximum size.
        '''

        seen = set()
        l = 0
        res = 0

        for r in range(len(s)):
            while s[r] in seen :
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
            res = max(res, r-l+1)
        return res

        



