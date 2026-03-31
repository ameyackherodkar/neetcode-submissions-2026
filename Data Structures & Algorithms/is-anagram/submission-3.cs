public class Solution {
    public bool IsAnagram(string s, string t) {
        bool result = true;
        char[] sChar = s.ToCharArray();
        char[] tChar = t.ToCharArray();
        Dictionary<char,int> dictionary = new Dictionary<char,int>();
        if(sChar.Length != tChar.Length) result = false;
        foreach(char c in sChar){
            if(dictionary.ContainsKey(c)){
                dictionary[c] += 1;
            }
            else{
                dictionary.Add(c,1);
            }
        }

        foreach(char c in tChar){
            if(dictionary.ContainsKey(c) && dictionary[c]> 0){
                dictionary[c] -= 1;
            }
            else{
                return false;
            }
        }
        
        // foreach(KeyValuePair<char,int> kvp in dictionary){
        //     if(kvp.Value != 0){
        //         return false;
        //     }
        // }
        return result;
    }
}
