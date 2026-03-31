class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        store = {}

        for charS in s :
            if charS in store:
                store[charS] += 1
            else:
                store[charS] = 1

        for charT in t:
            if (charT in store) and store[charT] > 0:
                store[charT] -= 1
            else:
                return False
        
        return True