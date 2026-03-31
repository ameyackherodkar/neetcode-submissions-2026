public class Solution {
    public int[] TwoSum(int[] numbers, int target) {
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
