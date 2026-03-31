public class Solution {

    public string Encode(IList<string> strs) {
        //4#neet4#code4#love3#you
        string output = "";
        foreach(string str in strs){
            int len = str.Length;
            output += len.ToString() + "#"+str;
        }
        return output;
    }

    public List<string> Decode(string s) {
        if(s == null) return null;
        List<string> res = new List<string>();
        int i = 0;
        while(i < s.Length){
            int j = i;
            while(s[j] != '#'){
                j++;
            }
            int len = int.Parse(s.Substring(i,j-i));
            res.Add(s.Substring(j+1,len));
            i = j+1+len;
        }
        return res;
   }
}
