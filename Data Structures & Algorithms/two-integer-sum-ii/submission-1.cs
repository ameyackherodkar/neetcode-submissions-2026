public class Solution {
    public int[] TwoSum(int[] numbers, int target) {
        int l = 0, r = numbers.Length-1;
        while(l < r){
            int sum = numbers[l] + numbers[r];
            if(sum == target) return new int[] {l+1,r+1};
            else if(sum < target) l++;
            else r--;
        }
        return new int[] {};
    }
    public int[] TwoSum_BruteForce(int[] numbers, int target) {
        for(int i = 0; i < numbers.Length;i++){
            int compliment = target - numbers[i];
            for(int j = 0; j < numbers.Length;j++){
                if(numbers[j] == compliment && i !=j){
                    return new int[] {i+1,j+1};
                }
            }
        }
        return new int[] {};
    }
}
