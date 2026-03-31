public class Solution {
    public int[] TwoSum(int[] nums, int target) {
        Dictionary<int,int> store = new Dictionary<int,int>();

        // for(int i = 0; i < nums.Length;i++){
        //     store.Add(nums[i],i);
        // }

        /*
        3 --> 0
        4 --> 1
        5 --> 2
        6 --> 3 
              
        */

        for(int i = 0; i < nums.Length; i++){
            int compliment = target - nums[i];
            if(store.ContainsKey(compliment) && store[compliment]!=i) 
                return new int[] {store[compliment],i};
            else
                 store.Add(nums[i],i);
        }
        return new int[0];
    }
}
