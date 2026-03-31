public class Solution {
    public bool hasDuplicate(int[] nums) {
        HashSet<int> store = new HashSet<int>();
        foreach(int num in nums){
            if(store.Contains(num)) return true;
            else 
                store.Add(num);
        }
        return false;
    }
}