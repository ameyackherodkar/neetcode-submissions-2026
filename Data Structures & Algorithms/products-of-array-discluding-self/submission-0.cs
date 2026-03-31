public class Solution {
    public int[] ProductExceptSelf(int[] nums) {
        int[] result = new int[nums.Length];
        for(int i = 0; i < nums.Length;i++){
            result[i] = 1;
            for(int j = 0;j<nums.Length;j++){
                if(j!=i){
                    result[i] *= nums[j];
                }
            }
        }
        return result;
    }
}
