public class Solution {

    public bool hasDuplicate(int[] nums) {
        int n = nums.Length;

        HashSet<int> dictionary = new HashSet<int>();
        for(int i=0; i<n;i++){
            if(dictionary.Contains(nums[i])) return true;
            else{
                dictionary.Add(nums[i]);
            }
        }
        return false;
    }
    public bool hasDuplicate_BruteForce(int[] nums) {
        int n = nums.Length;
        Console.WriteLine(n.ToString());
        for(int i=0;i<n;i++){
            for(int j=0; j < n;j++){
                
                if(nums[i]==nums[j] && (i!=j)) { return true; }
            }
        }
        return false;
    }
}