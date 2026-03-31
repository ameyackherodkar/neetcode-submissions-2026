class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #BRUTE FORCE : TC :O(n^2), SC:O(1)

        res = 0 

        # for l in range(len(heights)):
        #     for r in range(l+1,len(heights)):
        #         area = (r - l) * min(heights[l],heights[r])
        #         res = max(res,area)

        # return res

        #Approach 2 : Two pointer TC:O(n) SC:O(1)
        l, r = 0, len(heights)-1
        while(l<r):
            area = (r - l) * min(heights[l],heights[r])
            res = max(res,area)
            if heights[l] < heights[r] :
                l += 1
            else:
                r -= 1

        return res
        
        
