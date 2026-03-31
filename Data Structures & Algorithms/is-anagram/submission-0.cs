public class Solution {
    public bool IsAnagram(string s, string t) {
        char[] sChar = s.ToCharArray();
        char[] tChar = t.ToCharArray();
        Dictionary<char,int> dictionary = new Dictionary<char,int>();

        foreach(char c in sChar){
            if(dictionary.ContainsKey(c)){
                dictionary[c] += 1;
            }
            else{
                dictionary.Add(c,1);
            }
        }

        foreach(char c in tChar){
            if(dictionary.ContainsKey(c)){
                dictionary[c] -= 1;
            }
            else{
                return false;
            }
        }
        
        foreach(KeyValuePair<char,int> kvp in dictionary){
            if(kvp.Value != 0){
                return false;
            }
        }
        return true;
    }
}
