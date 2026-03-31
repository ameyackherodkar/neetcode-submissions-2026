public class Solution {
    public int[] ProductExceptSelf(int[] nums) {
        int n = nums.Length;
        int[] res = new int[n];
        int[] pre = new int[n];
        int[] suf = new int[n];
        pre[0] = 1;
        suf[n-1] = 1;

        for(int i = 1; i < n;i++){
            pre[i] = pre[i - 1] * nums[i-1]; 
        }
        for(int i = n-2;i >=0;i--){
            suf[i] = suf[i + 1] * nums[i+1];
        }
        for(int i = 0; i < n; i++){
            res[i] = pre[i]*suf[i];
        }
        return res;
    }

    // public int[] ProductExceptSelf_bruteForce(int[] nums) {
    //     int[] result = new int[nums.Length];
    //     for(int i = 0; i < nums.Length;i++){
    //         result[i] = 1;
    //         for(int j = 0;j<nums.Length;j++){
    //             if(j!=i){
    //                 result[i] *= nums[j];
    //             }
    //         }
    //     }
    //     return result;
    // }
}
