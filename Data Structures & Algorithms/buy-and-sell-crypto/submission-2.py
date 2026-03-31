class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        Approaches :
        1. Brute Force : use two for loops with i from 0 to n and j from i+1 to n and cal profit and update max_profit.
        2. Two pointer : left ptr = buy, right ptr = sell, while r< len(prices), start with l = 0 and r = 1, if l< r, update profit to max profit, else update l = r
        """
        # max_profit = 0

        # for i in range(len(prices)):
        #     for j in range(i+1,len(prices)):
        #         profit = prices[j] - prices[i]
        #         max_profit = max(max_profit,profit)

        # return max_profit
        l,r = 0,1

        max_profit = 0
        while(r < len(prices)):
            if prices[l]<prices[r]:
                profit = prices[r] - prices[l]
                max_profit = max(max_profit,profit)
            else:
                l = r
            
            r += 1
        
        return max_profit

        



            