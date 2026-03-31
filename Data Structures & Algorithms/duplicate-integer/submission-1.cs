public class Solution {
    public bool duplicate = false; 
    public bool hasDuplicate(int[] nums) {
        if(nums.Length <= 0){ return false; }
        optimized_helper(nums);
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

    public void optimized_helper(int[] nums){
        HashSet<int> hashSet = new HashSet<int>();
        for(int i = 0; i < nums.Length;i++){
            if(!(hashSet.Contains(nums[i]))){
                hashSet.Add(nums[i]);
            }else{
                duplicate = true;
            }
        }
    }
}
