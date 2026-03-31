public class Solution {
    public List<List<string>> GroupAnagrams(string[] strs) {
        var groupedAnagram = new List<List<string>>();
        var store = new Dictionary<string,List<string>>();
        foreach(string str in strs){
            Char[] cArr = str.ToCharArray();
            Array.Sort(cArr);
            string sorted = new string(cArr);
            if(!store.ContainsKey(sorted)){
                store.Add(sorted, new List<string>(){str});
            }
            else{
                store[sorted].Add(str);
            }
        }
        groupedAnagram = store.Values.ToList();
        return groupedAnagram;
    }
}
