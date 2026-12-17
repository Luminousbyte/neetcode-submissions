class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hmps, hmpt = defaultdict(int),defaultdict(int)
        for i in s:
            hmps[i] += 1
        for j in t:
            hmpt[j] += 1
        return hmps == hmpt