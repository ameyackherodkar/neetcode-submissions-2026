public class Solution {
    public bool duplicate = false; 
    public bool hasDuplicate(int[] nums) {
        if(nums.Length <= 0){ return false; }
        bruteforce_helper(nums);
        return duplicate;
    }

    public void bruteforce_helper(int[] nums){
        for(int i=0; i <= nums.Length-1;i++){
            for(int j=0;j <= nums.Length-1;j++){
                if((nums[i] == nums[j]) && (i != j)){
                    duplicate = true;
                }
            }
        }
    }
}
