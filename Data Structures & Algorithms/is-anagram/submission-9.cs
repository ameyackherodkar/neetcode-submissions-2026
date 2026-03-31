public class Solution {
    public bool IsAnagram(string s, string t) {
        char[] sChar = s.ToCharArray();
        char[] tChar = t.ToCharArray();

        if(sChar.Length != tChar.Length) 
            return false;
        Dictionary<char,int> store = new Dictionary<char,int>();

        foreach(char sC in sChar){
            if(store.ContainsKey(sC)) 
                store[sC] += 1;
            else
                store.Add(sC,1);
        }

        foreach(char tC in tChar){
            if(store.ContainsKey(tC) && store[tC] > 0)
                store[tC] -= 1;
            else
                return false;
        }

        return true;

    }
}
