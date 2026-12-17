class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        sets, sett = {}, {}
        for i in s:
            sets[i] = 0
        for j in t:
            sett[j] = 0
        
        for i in s:
            sets[i] += 1
        
        for j in t:
            sett[j] += 1

        return sets == sett