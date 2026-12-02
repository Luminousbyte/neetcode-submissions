class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        hashmap1 = defaultdict(int)
        for i in s:
            hashmap1[i] += 1

        hashmap2 = defaultdict(int)
        for j in t:
            hashmap2[j] += 1

        return hashmap1 == hashmap2