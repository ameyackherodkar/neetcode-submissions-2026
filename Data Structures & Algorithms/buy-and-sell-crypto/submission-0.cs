public class Solution {
    public int MaxProfit(int[] prices) {
        int n = prices.Length;
        int res = 0;
        for(int i = 0; i < n;i++){
            int buy = prices[i];
            for(int j = i + 1; j < prices.Length;j++){
                int sell = prices[j];
                res = Math.Max(res,sell-buy);
            }
        }
        return res;
    }
}
