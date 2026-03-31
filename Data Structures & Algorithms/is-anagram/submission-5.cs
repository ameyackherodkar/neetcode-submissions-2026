public class Solution {
    public bool IsAnagram(string s, string t) {
        char[] sChar = s.ToCharArray();
        char[] tChar = t.ToCharArray();
        if(s.Length != t.Length) return false;
        bool output = helper_bruteforce(sChar,tChar);
        return output;
    }

    public bool helper_bruteforce(char[] s, char[] t){
            Dictionary<char,int> table = new Dictionary<char,int>();
            for(int i=0; i < s.Length;i++){
                if(table.ContainsKey(s[i])) {
                    table[s[i]] += 1;
                }
                else{
                    table.Add(s[i],1);
                } 
            }

            for(int j=0; j < t.Length;j++){
                if(table.ContainsKey(t[j]) && table[t[j]]> 0) {
                    table[t[j]] -= 1;
                }
                else{
                    return false;
                }
            }
        return true;
    }
}
