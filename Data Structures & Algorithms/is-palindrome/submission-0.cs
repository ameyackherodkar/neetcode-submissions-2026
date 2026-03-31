public class Solution {
    public bool IsPalindrome(string s) {
        string validString = "";
        foreach(char c in s){
            if(char.IsLetterOrDigit(c)){
                validString += char.ToLower(c);
            }
        }
        int left = 0, right = validString.Length-1;
        while(left<right){
            Console.WriteLine("I'm here");
            if(validString[left]==validString[right]){
                left++;right--;
            }
            else{
                return false;
            }
        }
        return true;
    }
}
